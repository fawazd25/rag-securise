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


def empreinte_morceaux() -> str:
    """SHA-256 du fichier de morceaux : si les morceaux changent, l'index doit être reconstruit."""
    h = hashlib.sha256()
    h.update(f"{MODELE_PLONGEMENTS}|section+texte|".encode())
    with MORCEAUX.open("rb") as f:
        while bloc := f.read(1024 * 1024):
            h.update(bloc)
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
    def __init__(self, morceaux: list[dict]):
        client = chromadb.PersistentClient(
            path=str(DOSSIER_CHROMA), settings=Settings(anonymized_telemetry=False)
        )
        empreinte = empreinte_morceaux()
        self.collection = client.get_or_create_collection(
            "morceaux", metadata={"hnsw:space": "cosine"}
        )

        meta = self.collection.metadata or {}
        if self.collection.count() == 0 or meta.get("empreinte") != empreinte:
            client.delete_collection("morceaux")
            self.collection = client.create_collection(
                "morceaux",
                metadata={"hnsw:space": "cosine", "empreinte": empreinte},
            )
            ids = [m["id"] for m in morceaux]
            textes = [f"{m['section']} {m['texte']}" for m in morceaux]
            self.collection.add(ids=ids, embeddings=plonger(textes))
            print(f"index reconstruit ({len(morceaux)} morceaux)")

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
    def __init__(self, morceaux: list[dict], k_rrf: int = 60, profondeur: int = 20):
        self.bm25 = RechercheBM25(morceaux)
        self.dense = RechercheDense(morceaux)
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
