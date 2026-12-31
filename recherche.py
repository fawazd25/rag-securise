"""Recherche de passages dans les morceaux du corpus."""
import json
import re
import unicodedata
from pathlib import Path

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
