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

## 2026-12-31 : prédiction avant la première mesure BM25
- Mesure prévue : rappel@5 et MRR@10 sur les 17 questions de réglage avec réponse (14 en anglais, 3 en français).
- Attendu : BM25 trouve bien les questions littérales en anglais, moins bien les reformulées, et presque aucune des 3 questions en français, qui ne partagent quasiment aucun mot avec un corpus en anglais.
- Prédiction écrite avec l'aide de l'assistant, avant tout résultat.

## 2026-12-31 : première mesure, BM25 seul (réglage, 17 questions)
- Rappel@5 88,2 % (15/17), MRR@10 0,824. Anglais 14/14 (13 au rang 1), français 1/3.
- Prédiction fausse pour les reformulées en anglais : 4/4 au rang 1. Les reformulations naturelles
  gardent les termes courants du domaine (quantized, rate limits…), ce qui suffit à BM25.
- Échecs : q014 et q039 (français, aucun mot transparent). q008 trouvée au rang 2 grâce à
  « notification », « inférence ».
- q030 au rang 2 : concurrence entre morceaux des annexes de correspondance OWASP (prévu).
- Conséquence : le gain attendu des plongements porte sur le français et le MRR, pas sur le rappel anglais.
- Mots vides français ajoutés : MRR 0,824 → 0,853 (q008 rang 2 → 1), rappel inchangé, anglais inchangé.