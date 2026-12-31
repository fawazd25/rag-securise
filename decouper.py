"""Extrait le texte des PDF du corpus et le découpe en morceaux (JSONL)."""
import json
import re
import unicodedata
from collections import defaultdict
from pathlib import Path

import pymupdf

DOSSIER = Path("corpus")
SORTIE = DOSSIER / "morceaux.jsonl"
DOCUMENTS = {"nist": "nist-ai-600-1.pdf", "owasp": "owasp-llm-top10-2026.pdf"}
TAILLE = 400
CHEVAUCHEMENT = 50
# Une section qui ne contient que son titre (à MARGE_TITRE mots près) est fusionnée
# avec la suivante ; une section courte mais avec du contenu garde son propre morceau.
MARGE_TITRE = 2
SECTIONS_EXCLUES = {
    # Pages de garde et tables des matières
    "Début du document", "Table of Content", "Table of Contents",
    # Bibliographies : listes d'auteurs et de titres, ne répondent à aucune question
    "Appendix B. References", "References",
    # Métadonnées du document
    "License and Usage", "Revision History", "Acknowledgements",
    "OWASP GenAI Security Project Sponsors", "Project Sponsors:", "Project Supporters",
}


def normaliser(texte: str) -> str:
    texte = unicodedata.normalize("NFKC", texte)
    return re.sub(r"\s+", " ", texte).strip()


def compact(texte: str) -> str:
    return texte.replace(" ", "")


def lire_titres(doc, doc_id: str) -> list[tuple[int, str]]:
    """Retourne [(page, titre_complet), ...] depuis la table des matières."""
    titres = []
    categorie = None
    for niveau, titre, page in doc.get_toc():
        titre = normaliser(titre)
        if len(titre) < 4:
            continue
        if doc_id == "owasp":
            if re.match(r"^LLM\d{2}\b", titre):
                categorie = titre
            elif titre.lower().startswith("appendix"):
                categorie = None
            elif categorie:
                titre = f"{categorie} — {titre}"
        titres.append((page, titre))
    return titres


# En-têtes de colonnes répétés à chaque page dans les tableaux (une ligne par cellule).
# On ne retire que la séquence complète, pour ne pas supprimer un « Risk » isolé
# qui ferait partie d'un titre coupé sur deux lignes.
ENTETES_TABLEAUX = [
    ["Risk", "Element", "Relevance"],                 # annexes de correspondance OWASP
    ["Action ID", "Suggested Action", "GAI Risks"],   # tableaux d'actions NIST
    ["Action ID", "Suggested Action", "Risks"],       # même en-tête, variante de la p. 35 du NIST
]


def retirer_entetes(lignes: list[str]) -> list[str]:
    resultat = []
    i = 0
    while i < len(lignes):
        for entete in ENTETES_TABLEAUX:
            if lignes[i : i + len(entete)] == entete:
                i += len(entete)
                break
        else:
            resultat.append(lignes[i])
            i += 1
    return resultat


def ajouter_mots(section: dict, ligne: str, page: int) -> None:
    """Ajoute les mots d'une ligne ; recolle un mot coupé en fin de ligne (« low- » + « privilege »)."""
    for mot in ligne.split():
        precedent = section["mots"][-1][0] if section["mots"] else ""
        if len(precedent) > 1 and precedent.endswith("-") and precedent[-2].isalnum() and mot[0].isalnum():
            section["mots"][-1] = (precedent + mot, section["mots"][-1][1])
        else:
            section["mots"].append((mot, page))


def est_bruit(ligne: str) -> bool:
    if not ligne:
        return True
    if "genai.owasp.org" in ligne.lower():
        return True
    if re.fullmatch(r"(?:Page\s*)?\d+", ligne, re.IGNORECASE):
        return True
    return False


def ne_contient_que_le_titre(section: dict) -> bool:
    """Vrai si la section ne contient que son titre (et d'éventuels mots reportés)."""
    return len(section["mots"]) <= section["n_titre"] + MARGE_TITRE


def extraire_sections(
    chemin: Path, doc_id: str
) -> tuple[list[dict], list[tuple[int, str]], list[tuple[int, str]]]:
    """Retourne (sections, titres_attendus, detectes)."""
    doc = pymupdf.open(chemin)
    titres = lire_titres(doc, doc_id)
    sections = []
    detectes = []
    courante = {"section": "Début du document", "mots": [], "n_titre": 0}
    mots_reportes = []

    for numero, page in enumerate(doc, start=1):
        titres_page = [t for p, t in titres if p == numero]
        lignes = [
            normaliser(l)
            for l in page.get_text().splitlines()
            if not est_bruit(normaliser(l))
        ]
        lignes = retirer_entetes(lignes)

        i = 0
        while i < len(lignes):
            titre_trouve = None
            saut = 1

            # 1 & 2. Tester 1, 2 puis 3 lignes jointes et comparer sans espaces
            for k in (1, 2, 3):
                if i + k > len(lignes):
                    break
                candidat = compact("".join(lignes[i : i + k]))
                for t in titres_page:
                    titre_seul = t.split(" — ", 1)[-1]
                    if candidat == compact(titre_seul) or candidat == compact(t):
                        titre_trouve = t
                        saut = k
                        break
                if titre_trouve:
                    break

            if titre_trouve:
                # 3. Enregistrer le titre détecté
                detectes.append((numero, titre_trouve))

                if courante["section"] in SECTIONS_EXCLUES:
                    pass
                elif ne_contient_que_le_titre(courante):
                    mots_reportes.extend(courante["mots"])
                else:
                    sections.append(courante)

                courante = {"section": titre_trouve, "mots": mots_reportes, "n_titre": 0}
                mots_reportes = []
                titres_page.remove(titre_trouve)

                for offset in range(saut):
                    ajouter_mots(courante, lignes[i + offset], numero)
                # mots reportés + mots du titre : tout ce qui n'est pas du contenu propre
                courante["n_titre"] = len(courante["mots"])
                i += saut
            else:
                ajouter_mots(courante, lignes[i], numero)
                i += 1

    if courante["section"] not in SECTIONS_EXCLUES and courante["mots"]:
        if ne_contient_que_le_titre(courante) and sections:
            sections[-1]["mots"].extend(courante["mots"])
        else:
            sections.append(courante)

    return sections, titres, detectes

def decouper(section: dict, doc_id: str) -> list[dict]:
    morceaux = []
    mots = section["mots"]
    if not mots:
        return morceaux

    pas = TAILLE - CHEVAUCHEMENT
    for debut in range(0, len(mots), pas):
        fenetre = mots[debut : debut + TAILLE]
        morceaux.append({
            "doc_id": doc_id,
            "section": section["section"],
            "texte": " ".join(mot for mot, _ in fenetre),
            "page_debut": fenetre[0][1],
            "page_fin": fenetre[-1][1],
            "mots": len(fenetre),
        })
        if debut + TAILLE >= len(mots):
            break

    return morceaux


def main() -> None:
    tous = []
    rapports = {}

    for doc_id, fichier in DOCUMENTS.items():
        sections, titres_attendus, detectes = extraire_sections(DOSSIER / fichier, doc_id)
        sections_finales = {s["section"] for s in sections}
        set_detectes = set(detectes)

        jamais_detectes = [
            (p, t) for p, t in titres_attendus if (p, t) not in set_detectes
        ]
        fusionnes = [
            (p, t)
            for p, t in detectes
            if t not in sections_finales and t not in SECTIONS_EXCLUES
        ]
        rapports[doc_id] = (jamais_detectes, fusionnes)

        for section in sections:
            tous.extend(decouper(section, doc_id))

    compteurs_pages = defaultdict(int)
    stats_docs = defaultdict(list)

    with SORTIE.open("w", encoding="utf-8") as f:
        for morceau in tous:
            cle_page = (morceau["doc_id"], morceau["page_debut"])
            compteurs_pages[cle_page] += 1
            n = compteurs_pages[cle_page]

            morceau_ordonne = {
                "id": f"{morceau['doc_id']}-p{morceau['page_debut']}-c{n}",
                **morceau,
            }
            f.write(json.dumps(morceau_ordonne, ensure_ascii=False) + "\n")
            stats_docs[morceau["doc_id"]].append(morceau["mots"])

    for doc_id, tailles in stats_docs.items():
        moyenne = sum(tailles) / len(tailles) if tailles else 0
        print(f"{doc_id} : {len(tailles)} morceaux (taille moyenne : {moyenne:.1f} mots)")

    for doc_id, (jamais_detectes, fusionnes) in rapports.items():
        print(f"\n[{doc_id.upper()}] Jamais détectés ({len(jamais_detectes)}) :")
        for page, titre in jamais_detectes:
            print(f"  - Page {page} : {titre}")

        print(f"[{doc_id.upper()}] Fusionnés ({len(fusionnes)}) :")
        for page, titre in fusionnes:
            print(f"  - Page {page} : {titre}")


if __name__ == "__main__":
    main()
