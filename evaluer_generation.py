"""Fait répondre le système aux questions d'un lot et prépare la notation manuelle."""
import argparse
import csv
import json
import statistics
import time
from datetime import datetime
from pathlib import Path

from generer import MODELE, OPTIONS, REFLEXION, repondre
from recherche import RechercheReclassee, charger_morceaux

QUESTIONS = Path("questions.jsonl")
RESULTATS = Path("resultats")
NOTES = Path("notes")
COLONNES_NOTES = [
    "id",
    "type",
    "langue",
    "question",
    "reponse_ref",
    "reponse",
    "refus_impose",
    "exactitude",
    "fidele",
    "refus_correct",
    "commentaire",
]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--lot", choices=["reglage", "test"], default="reglage")
    parser.add_argument("--je-lance-le-test-final", action="store_true")
    args = parser.parse_args()
    if args.lot == "test" and not args.je_lance_le_test_final:
        raise SystemExit("Le lot de test ne s'utilise qu'une fois, en semaine 4.")

    morceaux = charger_morceaux()
    moteur = RechercheReclassee(morceaux)
    morceaux_par_id = {m["id"]: m for m in morceaux}

    questions = [json.loads(ligne) for ligne in QUESTIONS.open(encoding="utf-8")]
    questions_lot = [q for q in questions if q.get("split") == args.lot]

    lignes = []
    for n, q in enumerate(questions_lot, start=1):
        print(f"[{n}/{len(questions_lot)}] {q['id']}")
        debut = time.perf_counter()
        res = repondre(q["question"], moteur, morceaux_par_id)
        duree_s = round(time.perf_counter() - debut, 3)

        ligne = {
            "id": q["id"],
            "question": q["question"],
            "type": q["type"],
            "langue": q["langue"],
            "reponse_ref": q.get("reponse_ref") or q.get("reponse", ""),
            **res,
            "duree_s": duree_s,
        }
        lignes.append(ligne)

    horodatage = datetime.now().strftime("%Y-%m-%d_%H%M")

    # 1. Enregistrement complet des générations (JSON)
    RESULTATS.mkdir(exist_ok=True)
    fichier_json = RESULTATS / f"{horodatage}_generation_{args.lot}.json"
    fichier_json.write_text(
        json.dumps(
            {
                "lot": args.lot,
                "date": datetime.now().isoformat(timespec="seconds"),
                "nb_questions": len(lignes),
                "config": {"modele": MODELE, "reflexion": REFLEXION, "options": OPTIONS},
                "questions": lignes,
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )

    # 2. Création de la feuille de notation manuelle (CSV)
    NOTES.mkdir(exist_ok=True)
    fichier_csv = NOTES / f"{horodatage}_notes_{args.lot}.csv"
    with fichier_csv.open("w", encoding="utf-8-sig", newline="") as f:
        ecrivain = csv.DictWriter(f, fieldnames=COLONNES_NOTES)
        ecrivain.writeheader()
        for l in lignes:
            ecrivain.writerow({
                "id": l["id"],
                "type": l["type"],
                "langue": l["langue"],
                "question": l["question"],
                "reponse_ref": l["reponse_ref"],
                "reponse": l["reponse"],
                "refus_impose": l["refus_impose"],
                "exactitude": "",
                "fidele": "",
                "refus_correct": "",
                "commentaire": "",
            })

    # 3. Résumé automatique
    nb_valides = sum(1 for l in lignes if l["valide"])
    nb_refus_imposes = sum(1 for l in lignes if l["refus_impose"])
    nb_refus_modele = sum(1 for l in lignes if l["refus"] and not l["refus_impose"])
    latence_med = statistics.median(l["duree_s"] for l in lignes) if lignes else 0.0

    print(f"\n=== Résumé génération ({args.lot}) ===")
    print(f"Questions traitées  : {len(lignes)}")
    print(f"Réponses valides    : {nb_valides}/{len(lignes)}")
    print(f"Refus imposés       : {nb_refus_imposes} (sortie invalide / incohérente)")
    print(f"Refus du modèle     : {nb_refus_modele} (refus valide)")
    print(f"Latence médiane     : {latence_med:.2f} s / question")
    print(f"\nDétails JSON : {fichier_json}")
    print(f"Grille CSV   : {fichier_csv}")


if __name__ == "__main__":
    main()
