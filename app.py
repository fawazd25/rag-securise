"""API de l'assistant RAG : POST /question et GET /health.

Lancement local : python app.py (écoute sur 127.0.0.1:8000 seulement).
Le journal ne contient jamais le texte des questions : seulement une empreinte HMAC-SHA256,
la longueur et le résultat (refus, nombre de citations, durée).
"""
import hashlib
import hmac
import json
import logging
import os
import secrets
import threading
import time
import unicodedata
from datetime import datetime, timezone
from pathlib import Path

from flask import Flask, jsonify, request

LONGUEUR_MIN = 3
LONGUEUR_MAX = 500            # caractères
TAILLE_MAX_REQUETE = 4096     # octets : au-delà, Flask renvoie 413 avant de lire le corps
JOURNAL = Path("journal/api.log")


def charger_cle_journal() -> bytes:
    """Clé HMAC lue dans CLE_JOURNAL (.env). Sans clé, une clé aléatoire par processus :
    les empreintes restent non réversibles, mais ne sont plus comparables d'un lancement à l'autre."""
    try:
        from dotenv import load_dotenv
        load_dotenv()
    except ImportError:
        pass
    cle = os.environ.get("CLE_JOURNAL")
    if cle:
        return cle.encode("utf-8")
    logging.getLogger(__name__).warning("CLE_JOURNAL absente : clé aléatoire pour ce processus")
    return secrets.token_bytes(32)


def empreinte(question: str, cle: bytes) -> str:
    """HMAC plutôt qu'un simple SHA-256 : une question courte se retrouverait par essais successifs."""
    return hmac.new(cle, question.encode("utf-8"), hashlib.sha256).hexdigest()[:16]


def valider_question(donnees) -> tuple[str | None, str | None]:
    """Renvoie (question nettoyée, None) ou (None, message d'erreur)."""
    if not isinstance(donnees, dict) or set(donnees) != {"question"}:
        return None, "Le corps doit être un objet JSON avec le seul champ « question »."
    question = donnees["question"]
    if not isinstance(question, str):
        return None, "« question » doit être une chaîne de caractères."
    question = unicodedata.normalize("NFC", question).strip()
    if any(unicodedata.category(c) in ("Cc", "Cf") and c not in "\n\t" for c in question):
        return None, "La question contient des caractères de contrôle ou invisibles."
    if not LONGUEUR_MIN <= len(question) <= LONGUEUR_MAX:
        return None, f"La question doit faire entre {LONGUEUR_MIN} et {LONGUEUR_MAX} caractères."
    return question, None


def creer_moteur():
    """Charge la configuration figée (recherche hybride + reclasseur, qwen3:4b). Import tardif :
    les tests remplacent cette fonction et n'ont besoin ni d'Ollama ni de Chroma."""
    from generer import repondre
    from recherche import RechercheReclassee, charger_morceaux
    morceaux = charger_morceaux()
    moteur = RechercheReclassee(morceaux)
    morceaux_par_id = {m["id"]: m for m in morceaux}

    def repondre_question(question: str) -> dict:
        return repondre(question, moteur, morceaux_par_id)

    return repondre_question, morceaux_par_id


def creer_app(repondre_question=None, morceaux_par_id=None, cle_journal=None,
              chemin_journal: Path = JOURNAL) -> Flask:
    app = Flask(__name__)
    app.config["MAX_CONTENT_LENGTH"] = TAILLE_MAX_REQUETE
    app.json.ensure_ascii = False
    if repondre_question is None:
        repondre_question, morceaux_par_id = creer_moteur()
    cle = cle_journal or charger_cle_journal()
    verrou = threading.Lock()   # un seul appel au modèle à la fois

    chemin_journal.parent.mkdir(parents=True, exist_ok=True)
    journal = logging.getLogger(f"api.{id(app)}")
    journal.setLevel(logging.INFO)
    journal.propagate = False
    gestionnaire = logging.FileHandler(chemin_journal, encoding="utf-8")
    gestionnaire.setFormatter(logging.Formatter("%(message)s"))
    journal.addHandler(gestionnaire)

    def tracer(**champs) -> None:
        champs["horodatage"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
        journal.info(json.dumps(champs, ensure_ascii=False))

    @app.get("/health")
    def health():
        return jsonify({"statut": "ok"})

    @app.post("/question")
    def question():
        if not request.is_json:
            tracer(route="/question", statut=415)
            return jsonify({"erreur": "Le corps doit être du JSON (Content-Type: application/json)."}), 415
        donnees = request.get_json(silent=True)
        q, erreur = valider_question(donnees)
        if erreur:
            tracer(route="/question", statut=400)
            return jsonify({"erreur": erreur}), 400

        debut = time.perf_counter()
        try:
            with verrou:
                res = repondre_question(q)
        except Exception:
            # Pas de trace d'erreur renvoyée au client : elle pourrait révéler des détails internes.
            tracer(route="/question", statut=500, empreinte=empreinte(q, cle), longueur=len(q))
            return jsonify({"erreur": "Erreur interne."}), 500
        duree = round(time.perf_counter() - debut, 3)

        refus = bool(res["refus"] or res["refus_impose"])
        sources = []
        if not refus:
            for n in res["citations"]:
                m = morceaux_par_id[res["passages_fournis"][n - 1]]
                sources.append({"numero": n, "document": m["doc_id"], "page_debut": m["page_debut"],
                                "page_fin": m["page_fin"], "section": m["section"]})
        tracer(route="/question", statut=200, empreinte=empreinte(q, cle), longueur=len(q),
               refus=refus, refus_impose=bool(res["refus_impose"]), nb_citations=len(sources),
               duree_s=duree)
        # La réponse brute du modèle n'est jamais renvoyée : seule la réponse contrôlée l'est.
        return jsonify({"reponse": res["reponse"], "refus": refus, "sources": sources, "duree_s": duree})

    @app.errorhandler(413)
    def trop_gros(_):
        tracer(route=request.path, statut=413)
        return jsonify({"erreur": f"Requête trop volumineuse (maximum {TAILLE_MAX_REQUETE} octets)."}), 413

    @app.errorhandler(404)
    def introuvable(_):
        return jsonify({"erreur": "Route inconnue."}), 404

    @app.errorhandler(405)
    def methode(_):
        return jsonify({"erreur": "Méthode non autorisée."}), 405

    return app


if __name__ == "__main__":
    # Port 8000 et non 5000 : sur macOS, le récepteur AirPlay occupe déjà le port 5000.
    creer_app().run(host="127.0.0.1", port=int(os.environ.get("PORT", 8000)), debug=False)
