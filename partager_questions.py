"""Partage le jeu de questions en réglage / test, de façon stratifiée et reproductible."""
import json
import math
import random
import sys
from collections import defaultdict
from pathlib import Path

QUESTIONS = Path("questions.jsonl")
GRAINE = 42
PART_REGLAGE = 1 / 3


def groupe(q: dict) -> str:
    if q["type"] == "sans_reponse":
        return "sans_reponse"
    return f"avec_reponse-{q['langue']}"


def main() -> None:
    questions = [json.loads(l) for l in QUESTIONS.open(encoding="utf-8")]

    # Sécurité : refuser de repartager si un split est déjà rempli
    if any(q.get("split") for q in questions):
        print(
            "Erreur : au moins une question possède déjà un champ 'split' non vide. "
            "Partage annulé.",
            file=sys.stderr,
        )
        sys.exit(1)

    random.seed(GRAINE)
    strates = defaultdict(list)

    for q in questions:
        strates[groupe(q)].append(q)

    stats = {}
    for nom_strate in sorted(strates):
        liste_q = strates[nom_strate]
        random.shuffle(liste_q)

        if nom_strate == "avec_reponse-en":
            nb_reglage = math.ceil(len(liste_q) * PART_REGLAGE)
        else:
            nb_reglage = round(len(liste_q) * PART_REGLAGE)

        for i, q in enumerate(liste_q):
            q["split"] = "reglage" if i < nb_reglage else "test"

        stats[nom_strate] = (nb_reglage, len(liste_q) - nb_reglage)

    # Réécriture de questions.jsonl dans l'ordre d'origine
    with QUESTIONS.open("w", encoding="utf-8") as f:
        for q in questions:
            f.write(json.dumps(q, ensure_ascii=False) + "\n")

    # Affichage du résumé par strate puis des totaux
    total_reglage = 0
    total_test = 0
    for nom_strate in sorted(stats):
        n_reg, n_test = stats[nom_strate]
        total_reglage += n_reg
        total_test += n_test
        print(f"{nom_strate:<20} : réglage = {n_reg}, test = {n_test} (total = {n_reg + n_test})")

    print("-" * 52)
    print(f"{'TOTAL':<20} : réglage = {total_reglage}, test = {total_test} (total = {total_reglage + total_test})")


if __name__ == "__main__":
    main()
