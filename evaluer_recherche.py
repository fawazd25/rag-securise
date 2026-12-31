"""Mesure la qualité de la recherche sur les questions de réglage (rappel à 5, 10 et 20, MRR, latence)."""
import argparse
import json
import statistics
import time
from datetime import datetime
from pathlib import Path

from recherche import RechercheBM25, RechercheDense, RechercheHybride, charger_morceaux, RechercheReclassee, RechercheCohere
from verifier_questions import normaliser   # même normalisation que le vérificateur

QUESTIONS = Path("questions.jsonl")
RESULTATS = Path("resultats")


def morceaux_pertinents(question: dict, morceaux: list[dict]) -> set[str]:
    """Identifiants des morceaux qui contiennent au moins une citation de la question."""
    pertinents = set()

    for preuve in question.get("preuves", []):
        doc_id = preuve.get("doc_id") or preuve.get("doc")
        citation = preuve.get("citation") or preuve.get("texte", "")
        cit_norm = normaliser(citation)
        for m in morceaux:
            if m["doc_id"] == doc_id and cit_norm in m["texte_norm"]:
                pertinents.add(m["id"])
    if not pertinents:
        print(f"[ATTENTION] {question['id']} : aucun morceau pertinent trouvé (problème de données)")
    return pertinents


def evaluer(question: dict, resultats: list[str], pertinents: set[str]) -> dict:
    """Rappel à 5, 10 et 20 (un bon morceau est-il dans les N premiers ?) et rang réciproque (MRR@10)."""
    mesures = {f"rappel{n}": any(r in pertinents for r in resultats[:n]) for n in (5, 10, 20)}
    rr = 0.0
    for rang, r in enumerate(resultats[:10], start=1):
        if r in pertinents:
            rr = 1.0 / rang
            break
    mesures["rr"] = rr
    return mesures


def _moyennes(lignes: list[dict]) -> dict:
    if not lignes:
        return {"rappel5": 0.0, "rappel10": 0.0, "rappel20": 0.0, "mrr": 0.0}
    n = len(lignes)
    resultat = {cle: sum(1 for x in lignes if x[cle]) / n for cle in ("rappel5", "rappel10", "rappel20")}
    resultat["mrr"] = sum(x["rr"] for x in lignes) / n
    return resultat


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--lot", choices=["reglage", "test"], default="reglage")
    parser.add_argument("--je-lance-le-test-final", action="store_true")
    parser.add_argument("--methode", choices=["bm25", "dense", "hybride", "reclasse", "cohere"], default="bm25")
    parser.add_argument("--nom", help="étiquette du run dans le fichier de résultats (par défaut : la méthode)")
    args = parser.parse_args()
    if args.lot == "test" and not args.je_lance_le_test_final:
        raise SystemExit("Le lot de test ne s'utilise qu'une fois, en semaine 4.")
    if args.methode == "cohere" and args.lot != "reglage":
        raise SystemExit("Cohere ne sert qu'à la comparaison sur le lot de réglage (règle 2).")
    nom = args.nom or args.methode

    morceaux = charger_morceaux()
    for m in morceaux:
        m["texte_norm"] = normaliser(m["texte"])

    questions = [
        json.loads(ligne)
        for ligne in QUESTIONS.open(encoding="utf-8")
    ]
    questions_lot = [
        q for q in questions
        if q.get("split") == args.lot and q.get("type") == "avec_reponse"
    ]

    moteurs = {
        "bm25": RechercheBM25,
        "dense": RechercheDense,
        "hybride": RechercheHybride,
        "reclasse":RechercheReclassee,
        "cohere": RechercheCohere,
    }
    moteur = moteurs[args.methode](morceaux)
    lignes_eval = []
    details_questions = []
    ratees = []

    for q in questions_lot:
        pertinents = morceaux_pertinents(q, morceaux)
        debut = time.perf_counter()
        resultats_scores = moteur.chercher(q["question"], k=20)
        duree_s = time.perf_counter() - debut
        ids_trouves = [mid for mid, _ in resultats_scores]

        mesures = evaluer(q, ids_trouves, pertinents)

        rang_premier = None
        for rang, mid in enumerate(ids_trouves, start=1):
            if mid in pertinents:
                rang_premier = rang
                break

        ligne = {
            "id": q["id"],
            "langue": q["langue"],
            "style": q["style"],
            **mesures,
            "duree_s": round(duree_s, 3),
        }
        lignes_eval.append(ligne)

        details_questions.append({
            **ligne,
            "question": q["question"],
            "pertinents": sorted(pertinents),
            "resultats": [
                {"id": mid, "score": score}
                for mid, score in resultats_scores
            ],
            "rang_premier_pertinent": rang_premier,
        })

        if not mesures["rappel5"]:
            ratees.append((q["id"], q["question"], rang_premier))

    # Tableau des scores (global, par langue, par style)
    groupes = [
        ("Global", lignes_eval),
        ("Langue : en", [x for x in lignes_eval if x["langue"] == "en"]),
        ("Langue : fr", [x for x in lignes_eval if x["langue"] == "fr"]),
        ("Style : litteral", [x for x in lignes_eval if x["style"] == "litteral"]),
        ("Style : reformule", [x for x in lignes_eval if x["style"] == "reformule"]),
    ]

    print(f"=== Évaluation {nom} ({args.lot}) ===")
    print(f"{'Groupe':<20} | {'N':>3} | {'Rappel@5':>8} | {'Rappel@10':>9} | {'Rappel@20':>9} | {'MRR@10':>8}")
    print("-" * 72)
    scores_resume = {}
    for groupe, sous_ensemble in groupes:
        m = _moyennes(sous_ensemble)
        print(
            f"{groupe:<20} | {len(sous_ensemble):>3} | {m['rappel5']:>7.1%} | "
            f"{m['rappel10']:>8.1%} | {m['rappel20']:>8.1%} | {m['mrr']:>8.3f}"
        )
        scores_resume[groupe] = {"n": len(sous_ensemble), **{k: round(v, 4) for k, v in m.items()}}

    durees = [x["duree_s"] for x in lignes_eval]
    latence_mediane = statistics.median(durees) if durees else 0.0
    print(f"\nLatence médiane par question : {latence_mediane:.3f} s (max {max(durees, default=0):.3f} s)")

    # Affichage des questions ratées (hors top 5)
    print(f"\n--- Questions ratées (absentes du top 5 : {len(ratees)}/{len(lignes_eval)}) ---")
    for qid, texte_q, rang in ratees:
        info_rang = f"rang {rang}" if rang is not None else "absent"
        print(f"- [{qid}] ({info_rang}) : {texte_q}")

    # Enregistrement JSON
    RESULTATS.mkdir(exist_ok=True)
    horodatage = datetime.now().strftime("%Y-%m-%d_%H%M")
    fichier_sortie = RESULTATS / f"{horodatage}_{nom}_{args.lot}.json"
    rapport = {
        "methode": nom,
        "lot": args.lot,
        "date": datetime.now().isoformat(timespec="seconds"),
        "scores": scores_resume,
        "latence_mediane_s": round(latence_mediane, 3),
        "questions": details_questions,
    }
    fichier_sortie.write_text(
        json.dumps(rapport, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"\nRésultats enregistrés dans {fichier_sortie}")


if __name__ == "__main__":
    main()
