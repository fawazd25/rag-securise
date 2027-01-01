"""Chiffres du test unique, avec intervalles de confiance à 95 % par bootstrap (percentile, 10 000 tirages, graine 42)."""
import csv
import json
import random
import statistics
from pathlib import Path

RECHERCHE = Path("resultats/2027-01-01_1156_test_final_test.json")
GENERATION = Path("resultats/2027-01-01_1201_generation_test.json")
NOTES = Path("notes/2027-01-01_1201_notes_test.csv")
SORTIE = Path("resultats/synthese_test.json")
TIRAGES, GRAINE = 10_000, 42


def bootstrap(valeurs: list[int]) -> tuple[float, float, float]:
    """Proportion observée et intervalle à 95 % (rééchantillonnage des questions avec remise)."""
    rng = random.Random(GRAINE)
    n = len(valeurs)
    moyennes = sorted(sum(rng.choices(valeurs, k=n)) / n for _ in range(TIRAGES))
    return sum(valeurs) / n, moyennes[int(0.025 * TIRAGES)], moyennes[int(0.975 * TIRAGES) - 1]


def ligne(nom: str, valeurs: list[int]) -> dict:
    p, bas, haut = bootstrap(valeurs)
    print(f"{nom:52} {sum(valeurs):>3}/{len(valeurs):<3} {p:6.1%}  [{bas:6.1%} ; {haut:6.1%}]")
    return {"nom": nom, "k": sum(valeurs), "n": len(valeurs), "taux": round(p, 4),
            "ic95": [round(bas, 4), round(haut, 4)]}


def main() -> None:
    rech = json.loads(RECHERCHE.read_text(encoding="utf-8"))["questions"]
    gen = json.loads(GENERATION.read_text(encoding="utf-8"))["questions"]
    notes = {r["id"]: r for r in csv.DictReader(NOTES.open(encoding="utf-8-sig"))}
    avec = [q for q in gen if q["type"] == "avec_reponse"]
    sans = [q for q in gen if q["type"] == "sans_reponse"]
    repondues = [q for q in gen if not q["refus_impose"] and not q["refus"]]

    def trouve(q):  # un morceau pertinent parmi les 5 premiers passages
        return int(q["rappel5"])

    print(f"{'':52} {'k/n':>7} {'taux':>6}  IC 95 %")
    res = [
        ligne("Recherche : rappel@5 (global)", [trouve(q) for q in rech]),
        ligne("Recherche : rappel@5 (anglais)", [trouve(q) for q in rech if q["langue"] == "en"]),
        ligne("Recherche : rappel@5 (français)", [trouve(q) for q in rech if q["langue"] == "fr"]),
        ligne("Exactitude : réponses correctes (avec réponse)", [int(notes[q["id"]]["exactitude"] == "correcte") for q in avec]),
        ligne("Exactitude : correctes ou partielles", [int(notes[q["id"]]["exactitude"] in ("correcte", "partielle")) for q in avec]),
        ligne("Fidélité : réponses affichées fidèles", [int(notes[q["id"]]["fidele"] == "oui") for q in repondues]),
        ligne("Refus : questions sans réponse refusées", [int(notes[q["id"]]["refus_correct"] == "oui") for q in sans]),
        ligne("Refus à tort : questions avec réponse refusées", [int(notes[q["id"]]["exactitude"] == "refus") for q in avec]),
        ligne("Décision de refus correcte (toutes)", [int(notes[q["id"]]["refus_correct"] == "oui") for q in gen]),
    ]
    latence = statistics.median(q["duree_s"] for q in gen)
    print(f"\nLatence médiane de bout en bout : {latence:.2f} s par question")
    SORTIE.write_text(json.dumps({"tirages": TIRAGES, "graine": GRAINE, "resultats": res,
                                  "latence_mediane_s": round(latence, 2)}, ensure_ascii=False, indent=2),
                      encoding="utf-8")
    print(f"Synthèse : {SORTIE}")


if __name__ == "__main__":
    main()
