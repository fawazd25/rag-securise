"""Vérifie que chaque citation du jeu de questions apparaît dans un morceau du bon document et de la bonne page."""
import json
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

MORCEAUX = Path("corpus/morceaux.jsonl")
QUESTIONS = Path("questions.jsonl")


def normaliser(texte: str) -> str:
    texte = unicodedata.normalize("NFKC", texte)
    texte = texte.replace("•", " ")
    texte = re.sub(r"\s+", " ", texte).strip()
    texte = re.sub(r"(\w)-\s+(\w)", r"\1-\2", texte)
    return texte.lower()


def main() -> int:
    morceaux = [json.loads(l) for l in MORCEAUX.open(encoding="utf-8")]
    for m in morceaux:
        m["texte_norm"] = normaliser(m["texte"])

    questions = [json.loads(l) for l in QUESTIONS.open(encoding="utf-8")]
    erreurs = 0
    ids_vus = set()

    stats_langue = Counter()
    stats_type = Counter()
    stats_style = Counter()
    stats_doc = Counter()

    for q in questions:
        qid = q.get("id", "<sans-id>")

        # 1. Vérification des champs de la question
        if not qid or qid in ids_vus:
            print(f"[ERREUR] {qid} : identifiant manquant ou en doublon")
            erreurs += 1
        ids_vus.add(qid)

        langue = q.get("langue")
        if langue not in {"en", "fr"}:
            print(f"[ERREUR] {qid} : langue invalide ({langue!r})")
            erreurs += 1

        qtype = q.get("type")
        if qtype not in {"avec_reponse", "sans_reponse"}:
            print(f"[ERREUR] {qid} : type invalide ({qtype!r})")
            erreurs += 1

        style = q.get("style")
        if style not in {"litteral", "reformule"}:
            print(f"[ERREUR] {qid} : style invalide ({style!r})")
            erreurs += 1

        preuves = q.get("preuves", [])
        if qtype == "sans_reponse" and len(preuves) != 0:
            print(f"[ERREUR] {qid} : question 'sans_reponse' ne doit pas avoir de preuves")
            erreurs += 1
        elif qtype == "avec_reponse" and len(preuves) == 0:
            print(f"[ERREUR] {qid} : question 'avec_reponse' sans aucune preuve")
            erreurs += 1

        stats_langue[langue] += 1
        stats_type[qtype] += 1
        stats_style[style] += 1

        # 2. Vérification de chaque preuve (citation + document + page)
        for idx, preuve in enumerate(preuves, start=1):
            doc_id = preuve.get("doc_id") or preuve.get("doc")
            page = preuve.get("page")
            citation = preuve.get("citation") or preuve.get("texte", "")
            cit_norm = normaliser(citation)

            stats_doc[doc_id] += 1

            candidats = [
                m
                for m in morceaux
                if m["doc_id"] == doc_id and cit_norm in m["texte_norm"]
            ]

            if not candidats:
                print(f"[INTROUVABLE] {qid} (preuve {idx}, {doc_id} p.{page}) : « {citation} »")
                erreurs += 1
            else:
                bons_pages = [
                    m for m in candidats if m["page_debut"] <= page <= m["page_fin"]
                ]
                if not bons_pages:
                    pages_trouvees = ", ".join(
                        f"{m['id']} (p.{m['page_debut']}-{m['page_fin']})"
                        for m in candidats
                    )
                    print(
                        f"[MAUVAISE PAGE] {qid} (preuve {idx}, attendu {doc_id} p.{page}) "
                        f"trouvé dans : {pages_trouvees}"
                    )
                    erreurs += 1
                else:
                    ids_ok = ", ".join(m["id"] for m in bons_pages)
                    print(f"[OK] {qid} (preuve {idx}) -> {ids_ok}")

    # 3. Résumé final
    print("\n--- Résumé du jeu de questions ---")
    print(f"Total questions : {len(questions)} (erreurs : {erreurs})")
    print(f"Par langue      : {dict(stats_langue)}")
    print(f"Par type        : {dict(stats_type)}")
    print(f"Par style       : {dict(stats_style)}")
    print(f"Preuves par doc : {dict(stats_doc)}")

    return 1 if erreurs else 0


if __name__ == "__main__":
    sys.exit(main())
