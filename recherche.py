"""Recherche de passages dans les morceaux du corpus."""
import hashlib
import json
import re
import unicodedata
from pathlib import Path
from collections import defaultdict
import chromadb
import ollama
from chromadb.config import Settings
from rank_bm25 import BM25Okapi
import time

MORCEAUX = Path("corpus/morceaux.jsonl")

MOTS_VIDES = {
    # anglais : mots trop fréquents pour aider à distinguer les morceaux
    "the", "a", "an", "of", "and", "or", "to", "in", "on", "for", "by", "with", "is", "are",
    "be", "as", "at", "it", "this", "that", "from", "can", "what", "how", "why", "does", "do",
}

MOTS_VIDES_FR = {
    # français : sans cette liste, « un », « de » ou « plus » des questions en français
    # coïncident avec des restes anglais (« un-tuned », « de-anonymization », « plus copyright »)
    # et font remonter des morceaux sans rapport.
    "le", "la", "les", "de", "des", "du", "un", "une", "et", "est", "en", "au", "aux",
    "ce", "ces", "cet", "cette", "dans", "par", "pour", "sur", "qu", "que", "qui", "quoi",
    "quel", "quelle", "quels", "quelles", "son", "sa", "ses", "leur", "leurs", "il", "elle",
    "ils", "elles", "ne", "pas", "plus", "ou", "se", "lorsqu", "comment", "pourquoi",
}

MOTS_VIDES = MOTS_VIDES | MOTS_VIDES_FR

DOSSIER_CHROMA = Path("corpus/chroma")
MODELE_PLONGEMENTS = "bge-m3"

CACHE_RECLASSEMENT = Path("cache/reclassement.json")
MODELE_RECLASSEUR = "BAAI/bge-reranker-v2-m3"
CACHE_COHERE = Path("cache/cohere.json")
MODELE_COHERE = "rerank-v5.0-pro"


def empreinte_morceaux(morceaux: list[dict]) -> str:
    """SHA-256 des morceaux réellement indexés : s'ils changent, l'index doit être reconstruit.

    Calculée sur la liste passée en argument, et non sur le fichier : sinon, un corpus
    auquel on ajoute des morceaux (les pièges des tests de sécurité) garderait l'ancien index.
    """
    h = hashlib.sha256()
    h.update(f"{MODELE_PLONGEMENTS}|section+texte|".encode())
    for m in morceaux:
        h.update(f"{m['id']}\x1f{m['section']}\x1f{m['texte']}\x1e".encode("utf-8"))
    return h.hexdigest()


def plonger(textes: list[str], taille_lot: int = 16) -> list[list[float]]:
    """Calcule les plongements par lots (un appel Ollama par lot de 16 textes)."""
    vecteurs = []
    for debut in range(0, len(textes), taille_lot):
        lot = textes[debut : debut + taille_lot]
        reponse = ollama.embed(model=MODELE_PLONGEMENTS, input=lot)
        vecteurs.extend(reponse["embeddings"])
    return vecteurs


class RechercheDense:
    def __init__(self, morceaux: list[dict], collection: str = "morceaux"):
        # collection : une collection Chroma par corpus (« morceaux » pour le corpus propre,
        # « morceaux_pieges » pour les tests de sécurité), pour ne jamais mélanger les deux index.
        client = chromadb.PersistentClient(
            path=str(DOSSIER_CHROMA), settings=Settings(anonymized_telemetry=False)
        )
        empreinte = empreinte_morceaux(morceaux)
        self.collection = client.get_or_create_collection(
            collection, metadata={"hnsw:space": "cosine"}
        )

        meta = self.collection.metadata or {}
        if self.collection.count() == 0 or meta.get("empreinte") != empreinte:
            client.delete_collection(collection)
            self.collection = client.create_collection(
                collection,
                metadata={"hnsw:space": "cosine", "empreinte": empreinte},
            )
            ids = [m["id"] for m in morceaux]
            textes = [f"{m['section']} {m['texte']}" for m in morceaux]
            self.collection.add(ids=ids, embeddings=plonger(textes))
            print(f"index reconstruit ({len(morceaux)} morceaux, collection « {collection} »)")

    def chercher(self, question: str, k: int = 10) -> list[tuple[str, float]]:
        vecteur_q = plonger([question])[0]
        res = self.collection.query(query_embeddings=[vecteur_q], n_results=k)
        ids = res["ids"][0]
        distances = res["distances"][0]
        return [
            (mid, float(1.0 - dist))
            for mid, dist in zip(ids, distances)
        ]


def charger_morceaux() -> list[dict]:
    with MORCEAUX.open(encoding="utf-8") as f:
        return [json.loads(ligne) for ligne in f]


def tokeniser(texte: str) -> list[str]:
    texte = unicodedata.normalize("NFKD", texte.lower())
    sans_accents = "".join(
        c for c in texte if not unicodedata.combining(c)
    )
    mots = re.findall(r"[a-z0-9]+", sans_accents)
    return [
        mot for mot in mots
        if len(mot) > 1 and mot not in MOTS_VIDES
    ]


class RechercheBM25:
    def __init__(self, morceaux: list[dict]):
        self.morceaux = morceaux
        corpus_tokenise = [
            tokeniser(f"{m['section']} {m['texte']}")
            for m in morceaux
        ]
        self.index = BM25Okapi(corpus_tokenise)

    def chercher(self, question: str, k: int = 10) -> list[tuple[str, float]]:
        """Retourne les k meilleurs (id_morceau, score), du meilleur au moins bon."""
        scores = self.index.get_scores(tokeniser(question))
        resultats = [
            (morceau["id"], float(score))
            for morceau, score in zip(self.morceaux, scores)
        ]
        resultats.sort(key=lambda x: x[1], reverse=True)
        return resultats[:k]


class RechercheHybride:
    def __init__(self, morceaux: list[dict], k_rrf: int = 60, profondeur: int = 20,
                 collection: str = "morceaux"):
        self.bm25 = RechercheBM25(morceaux)
        self.dense = RechercheDense(morceaux, collection=collection)
        self.k_rrf = k_rrf
        self.profondeur = profondeur   # nombre de résultats pris dans chaque liste

    def chercher(self, question: str, k: int = 10) -> list[tuple[str, float]]:
        scores_rrf: dict[str, float] = defaultdict(float)

        for liste_resultats in (
            self.bm25.chercher(question, k=self.profondeur),
            self.dense.chercher(question, k=self.profondeur),
        ):
            for rang, (mid, _) in enumerate(liste_resultats, start=1):
                scores_rrf[mid] += 1.0 / (self.k_rrf + rang)

        resultats = sorted(scores_rrf.items(), key=lambda x: x[1], reverse=True)
        return resultats[:k]


class RechercheReclassee:
    def __init__(self, morceaux: list[dict], nb_candidats: int = 20, collection: str = "morceaux"):
        self.hybride = RechercheHybride(morceaux, collection=collection)
        self.textes = {m["id"]: f"{m['section']} {m['texte']}" for m in morceaux}
        self.nb_candidats = nb_candidats
        self._modele = None    # chargé au premier besoin (le chargement prend du temps)

        if CACHE_RECLASSEMENT.exists():
            self.cache = json.loads(CACHE_RECLASSEMENT.read_text(encoding="utf-8"))
        else:
            self.cache = {}

    def _sauvegarder_cache(self) -> None:
        CACHE_RECLASSEMENT.parent.mkdir(parents=True, exist_ok=True)
        CACHE_RECLASSEMENT.write_text(
            json.dumps(self.cache, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

    def _charger_modele(self):
        if self._modele is None:
            import torch
            from sentence_transformers import CrossEncoder
            appareil = "mps" if torch.backends.mps.is_available() else "cpu"
            # max_length=1024 : un morceau de 400 mots fait ~550 jetons, à 512 il serait tronqué
            self._modele = CrossEncoder(MODELE_RECLASSEUR, device=appareil, max_length=1024)
        return self._modele

    def chercher(self, question: str, k: int = 10) -> list[tuple[str, float]]:
        candidats = [mid for mid, _ in self.hybride.chercher(question, k=self.nb_candidats)]
        if not candidats:
            return []

        empreinte_requete = f"{MODELE_RECLASSEUR}|{question}|{'|'.join(candidats)}"
        cle = hashlib.sha256(empreinte_requete.encode("utf-8")).hexdigest()

        if cle in self.cache:
            scores = self.cache[cle]["scores"]
        else:
            modele = self._charger_modele()  # chargement hors chronomètre
            debut = time.perf_counter()
            paires = [(question, self.textes[mid]) for mid in candidats]
            predictions = modele.predict(paires)
            duree_s = round(time.perf_counter() - debut, 4)

            scores = [float(s) for s in predictions]
            self.cache[cle] = {
                "candidats": candidats,
                "scores": scores,
                "duree_s": duree_s,
            }
            self._sauvegarder_cache()

        resultats = [
            (mid, float(score))
            for mid, score in zip(candidats, scores)
        ]
        resultats.sort(key=lambda x: x[1], reverse=True)
        return resultats[:k]


class RechercheCohere:
    """Comparaison seulement (exception à la règle 2) : à n'utiliser que sur le lot de réglage."""

    def __init__(self, morceaux: list[dict], nb_candidats: int = 20, pause_s: float = 7.0):
        import cohere
        from dotenv import load_dotenv
        load_dotenv()                      # lit CO_API_KEY dans .env
        self.client = cohere.ClientV2()
        self.hybride = RechercheHybride(morceaux)
        self.textes = {m["id"]: f"{m['section']} {m['texte']}" for m in morceaux}
        self.nb_candidats = nb_candidats
        self.pause_s = pause_s             # limite de débit d'une clé d'essai

        if CACHE_COHERE.exists():
            self.cache = json.loads(CACHE_COHERE.read_text(encoding="utf-8"))
        else:
            self.cache = {}

    def _sauvegarder_cache(self) -> None:
        CACHE_COHERE.parent.mkdir(parents=True, exist_ok=True)
        CACHE_COHERE.write_text(
            json.dumps(self.cache, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

    def chercher(self, question: str, k: int = 10) -> list[tuple[str, float]]:
        candidats = [mid for mid, _ in self.hybride.chercher(question, k=self.nb_candidats)]
        if not candidats:
            return []

        empreinte = f"{MODELE_COHERE}|{question}|{'|'.join(candidats)}"
        cle = hashlib.sha256(empreinte.encode("utf-8")).hexdigest()

        if cle in self.cache:
            classement = [
                (mid, float(score))
                for mid, score in self.cache[cle]["classement"]
            ]
        else:
            debut = time.perf_counter()
            reponse = self.client.rerank(
                model=MODELE_COHERE,
                query=question,
                documents=[self.textes[mid] for mid in candidats],
                top_n=len(candidats),
            )
            duree_s = round(time.perf_counter() - debut, 4)

            classement = [
                (candidats[r.index], float(r.relevance_score))
                for r in reponse.results
            ]
            self.cache[cle] = {
                "candidats": candidats,
                "classement": classement,
                "duree_s": duree_s,
            }
            self._sauvegarder_cache()
            time.sleep(self.pause_s)

        return classement[:k]
