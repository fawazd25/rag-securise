## 2026-12-30

- J'ai créé le dépôt avec son environnement virtuel et un `.gitignore` qui exclut `corpus/`, pour que les PDF ne soient jamais publiés dans le dépôt.
- J'ai d'abord créé l'environnement avec Python 3.15, puis je suis passé à Python 3.13.18, car la 3.15 était trop récente pour chromadb et onnxruntime.
- J'ai calculé les empreintes SHA-256 de mes copies locales des deux PDF. Elles servent de référence pour vérifier les téléchargements :
  - NIST AI 600-1 : `6e73620ab6b64e90ef2c04bf0e0d6246185a2f4b1b13cab0df494496cff89b6a`
  - OWASP Top 10 for LLM Applications 2026 v1.0 : `ef87993a4e50ae9d83b41ff7a3d3e6320a82dfa8d4ec6bf98d0ce264b2e6108e`

## 2026-12-31

- `telecharger_corpus.py` télécharge les deux PDF depuis leurs sources officielles, vérifie leur empreinte et ne retélécharge pas un fichier déjà présent. Les fichiers téléchargés ont exactement les mêmes empreintes que mes copies locales.
- J'ai testé le contrôle en modifiant un caractère d'une empreinte attendue. Le script signale l'écart, renvoie le code de sortie 1 et supprime le fichier rejeté, qui est retéléchargé au lancement suivant.
- J'ai corrigé un bug du téléchargement : le script créait un dossier portant le nom du PDF au lieu du dossier parent, et l'écriture du fichier échouait.
- `decouper.py` découpe le corpus en 163 morceaux (61 pour le NIST, 102 pour l'OWASP) d'environ 400 mots, avec un chevauchement de 50 mots.
- Les sections viennent des signets des PDF. Certains titres étant coupés sur deux ou trois lignes, le script joint jusqu'à trois lignes et compare les textes sans espaces. Plus aucun titre de la table des matières n'échappe à la détection.
- Une section qui ne contient que son titre est fusionnée avec la suivante. Cela concerne les titres de catégorie LLM01 à LLM10, « A.1. Governance » et « Appendix B ». Une section courte qui a un vrai contenu garde son propre morceau.
- Les numéros de page suivent le lecteur PDF, où la couverture est la page 1, et non les numéros imprimés.
- J'ai exclu les pages de garde, les tables des matières, les bibliographies, la licence, l'historique des versions et les sponsors. Ces parties ne répondent à aucune question et risquaient de remonter dans les résultats sur de simples mots-clés.
- La relecture de 20 morceaux tirés au hasard a révélé deux défauts, que j'ai corrigés : les mots coupés en fin de ligne gardaient une espace (« low- privilege »), et les en-têtes de tableau répétés à chaque page coupaient les phrases (« Risk Element Relevance », « Action ID Suggested Action GAI Risks »).
- J'ai laissé tels quels une coquille de la source (le NIST écrit « GV4.3--001 »), des renvois de notes collés aux mots et des URL coupées dans les tableaux de l'annexe OWASP.
- Les annexes de correspondance de l'OWASP (environ 45 pages) citent toutes les catégories LLM01 à LLM10. Elles risquent de concurrencer les sections principales dans les résultats, ce qu'il faudra surveiller.
- J'ai écrit 60 questions de test à partir des PDF officiels : 50 avec réponse (40 en anglais, 10 en français) et 10 sans réponse (8 en anglais, 2 en français). 31 sont littérales et 29 reformulées. Chaque question avec réponse cite mot pour mot le passage qui la justifie, avec sa page.
- En relisant les questions, j'ai réécrit des reformulations trop forcées pour en faire des questions naturelles, et retiré la réponse de l'énoncé d'une question qui la donnait. J'ai aussi remplacé deux questions sans réponse portant sur un chiffre par des notions absentes du corpus (le chiffrement homomorphe et les attaques Rowhammer), pour que le refus ne dépende pas seulement de la demande d'un chiffre.
- `verifier_questions.py` contrôle les champs de chaque question et retrouve chaque citation dans un morceau du bon document et de la bonne page. Il ne signale aucune erreur sur les 60 questions. J'ai vérifié à la main que les 10 questions sans réponse n'ont vraiment pas de réponse dans le corpus.
- Par rapport à la répartition prévue, j'ai écrit 27 questions sur LLM01 à LLM10 au lieu de 25, une seule sur les annexes de correspondance de l'OWASP au lieu de 3, et 2 sur l'annexe du NIST au lieu de 3.
- `partager_questions.py` a partagé les questions en 20 de réglage et 40 de test, de façon stratifiée par type et par langue, avec la graine 42. L'arrondi supérieur pour la strate anglaise a été décidé avant le tirage. Le script refuse de repartager un jeu déjà partagé. Depuis le commit de gel, je ne modifie plus les questions de test.
- Les mesures qui suivent portent toutes sur les 17 questions de réglage avec réponse (14 en anglais, 3 en français). Le rappel@5 indique si un bon morceau figure parmi les 5 premiers résultats, et le MRR tient compte de son rang.
- Avant la première mesure, j'ai noté une prédiction établie avec l'aide de l'assistant : BM25 trouverait bien les questions littérales en anglais, moins bien les reformulées, et presque aucune question en français.
- BM25 seul obtient un rappel@5 de 88,2 % (15 questions sur 17) et un MRR de 0,824. Il trouve les 14 questions anglaises, dont 13 au premier rang, mais une seule question française sur trois.
- La prédiction était fausse pour les questions reformulées en anglais, trouvées toutes les quatre au premier rang. Mes reformulations restent naturelles et gardent les termes courants du domaine (« quantized », « rate limits »), ce qui suffit à BM25.
- Les deux échecs de BM25, q014 et q039, sont des questions en français sans mot proche de l'anglais. q008 a été trouvée grâce à des mots qui s'écrivent de la même façon dans les deux langues une fois les accents retirés (« notification », « inférence »).
- q030 n'arrive qu'au deuxième rang, battue par un autre morceau des annexes de correspondance de l'OWASP, comme je le craignais.
- Certains mots des questions françaises (« un », « de », « plus ») coïncidaient avec des fragments anglais rares comme « un-tuned », « de-anonymization » ou « plus copyright », et faisaient remonter des morceaux sans rapport. Avec une liste de mots vides français, le MRR passe de 0,824 à 0,853 : q008 monte du deuxième au premier rang, et rien ne change pour l'anglais.
- La recherche par plongements (bge-m3, stockés dans Chroma) obtient le même rappel@5 de 88,2 %, avec un MRR plus bas de 0,703. Elle trouve les trois questions françaises (q014 au premier rang, q039 au deuxième) mais perd en précision sur l'anglais : 12 questions sur 14, avec un MRR de 0,676.
- Ses deux échecs sont des questions anglaises. Pour q005, elle trouve des passages sur l'empoisonnement mais pas celui qui contient le chiffre demandé, qui n'arrive qu'au rang 8. Pour q006, elle associe « rate limits » au thème de la consommation de ressources (LLM06) au lieu de la fuite d'informations (LLM02).
- Les deux méthodes ne ratent pas les mêmes questions : chaque question manquée par l'une est trouvée par l'autre. C'est ce qui justifie de tester ensuite leur fusion.
- Les scores de similarité des plongements restent entre 0,4 et 0,7, y compris quand le premier résultat est faux. Ils serviront mal de seuil pour décider quand refuser de répondre.
