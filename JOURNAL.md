## 2026-12-30
- Dépôt créé, environnement virtuel, .gitignore (corpus/ exclu : pas de PDF dans le dépôt).
- Python 3.13.18
- Python 3.13 plutôt que 3.15 (trop récent pour chromadb et onnxruntime).
- Empreintes SHA-256 de référence du corpus (copies locales du 2026-12-30) :
  - NIST AI 600-1 : `6e73620ab6b64e90ef2c04bf0e0d6246185a2f4b1b13cab0df494496cff89b6a`
  - OWASP Top 10 for LLM Applications 2026 v1.0 : `ef87993a4e50ae9d83b41ff7a3d3e6320a82dfa8d4ec6bf98d0ce264b2e6108e`

## 2026-12-31
- telecharger_corpus.py : téléchargement + vérification SHA-256, idempotent.
- Les PDF téléchargés depuis les sources officielles ont les mêmes empreintes que mes copies locales.
- Bug corrigé : mkdir sur le fichier au lieu du dossier parent (créait un dossier nommé .pdf).

## 2026-12-31 (suite)
- decouper.py : 163 morceaux (NIST 61, OWASP 102), ~400 mots, chevauchement 50.
- Sections tirées des signets du PDF ; titres sur 1 à 3 lignes, comparaison sans espaces.
- Seules les sections réduites à leur titre sont fusionnées avec la suivante.
- Pages numérotées selon le PDF (la couverture est la page 1).
- Exclusions : pages de garde, tables des matières, bibliographies, licence, historique, sponsors.
- Relecture de 20 morceaux : corrigé les mots coupés en fin de ligne (« low- privilege ») et
  les en-têtes de tableau répétés (« Risk Element Relevance », « Action ID Suggested Action GAI Risks »).
- Laissé tel quel : coquille de la source (NIST « GV4.3--001 »), renvois de notes collés,
  URL coupées dans les tableaux de l'annexe OWASP.
- À surveiller en semaine 2 : les annexes de correspondance OWASP (~45 pages) citent toutes
  les catégories LLM01 à LLM10 et risquent de concurrencer les sections principales.