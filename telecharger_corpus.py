"""Télécharge le corpus depuis ses sources officielles et vérifie son intégrité."""
import hashlib
import sys
import urllib.request
from pathlib import Path

DOSSIER = Path("corpus")

SOURCES = [
    {
        "id": "nist-ai-600-1",
        "url": "https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf",
        "page": "https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence",
        "fichier": "nist-ai-600-1.pdf",
        "sha256": "6e73620ab6b64e90ef2c04bf0e0d6246185a2f4b1b13cab0df494496cff89b6a",
    },
    {
        "id": "owasp-llm-2026",
        "url": "https://genai.owasp.org/download/56857/?tmstv=1785822482",
        "page": "https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/",
        "fichier": "owasp-llm-top10-2026.pdf",
        "sha256": "ef87993a4e50ae9d83b41ff7a3d3e6320a82dfa8d4ec6bf98d0ce264b2e6108e",
    },
]


def empreinte(chemin: Path) -> str:
    h = hashlib.sha256()
    taille_bloc = 1024 * 1024

    with chemin.open("rb") as f:
        while bloc:= f.read(taille_bloc):
            h.update(bloc)

    return h.hexdigest()


def telecharger(url: str, destination: Path) -> None:
    req = urllib.request.Request(url, headers={"User-Agent": "rag-securise/0.1 (telechargement du corpus)"})

    with urllib.request.urlopen(req, timeout=60) as response:
        contenu = response.read()

    if not contenu.startswith(b"%PDF"):
        raise ValueError(f"Le contenu téléchargé depuis {url} n'est pas un PDF valide.")

    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(contenu)

def main() -> int:
    DOSSIER.mkdir(exist_ok=True)
    erreurs = 0
    for source in SOURCES:
        chemin = DOSSIER / source["fichier"]
        identifiant = source.get("id", source["fichier"])

        if not chemin.exists():
            try:
                telecharger(source["url"], chemin)
            except Exception as e:
                page = source.get("page", source["url"])
                print(f"[ERREUR] {identifiant} : échec du téléchargement ({e}).")
                print(f"         Ouvrir manuellement : {page}")
                erreurs += 1
                continue
        sha_calcule = empreinte(chemin)
        sha_attendu = source["sha256"].lower()

        if sha_calcule != sha_attendu:
            print(f"[ERREUR] {identifiant} : empreinte invalide")
            print(f"         Attendu : {sha_attendu}")
            print(f"         Calculé : {sha_calcule}")
            erreurs += 1
            chemin.unlink()
        else:
            print(f"[OK] {identifiant}")
    return 1 if erreurs else 0


if __name__ == "__main__":
    sys.exit(main())
