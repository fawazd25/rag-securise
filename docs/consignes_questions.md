# Consignes : écriture des questions de test

## But

Ce jeu de questions est l'examen du système. Il sert à mesurer :

- la recherche (semaine 2) : le bon passage est-il trouvé ? (rappel à 5, MRR) ;
- la génération (semaine 3) : la réponse est-elle fidèle aux sources ? le système refuse-t-il quand il le faut ?
- les chiffres finaux du README (semaine 4).

Les questions sont écrites et figées **avant** de construire la recherche et la génération,
pour ne pas ajuster le système à son propre examen.

## Composition (60 questions)

- **50 questions avec réponse** : 40 en anglais, 10 en français (réparties dans plusieurs parties).
- **10 questions sans réponse** (15 si possible, pour un taux de refus plus fiable).
- **Style** : environ moitié littérales (mêmes mots que le texte, teste BM25),
  moitié reformulées (autres mots, teste les plongements).
- **Au plus 5 questions à deux passages** (ex. comparer NIST et OWASP sur un même sujet).

## Répartition par partie (questions avec réponse)

| Partie | Pages (lecteur PDF) | Questions |
|---|---|---|
| OWASP LLM01 à LLM10 (description, exemples, prévention, scénarios) | 10–57 | 25 (2 à 3 par catégorie, 3 pour LLM01) |
| OWASP introduction (What's New, At a Glance) | 5–9 | 2 |
| OWASP annexes de correspondance (ATLAS, ATT&CK, NIST…) | 58–110 | 3 |
| NIST 1–2 (introduction, 12 risques de l'IA générative) | 5–16 | 9 |
| NIST 3 (tableaux d'actions GV, MP, MS, MG) | 16–50 | 8 |
| NIST annexe A (gouvernance, tests, provenance, incidents) | 51–57 | 3 |

## Méthode, pour chaque question avec réponse

1. Lire une section du PDF officiel (pas les guides 3C).
2. Repérer une information précise qu'un utilisateur réel chercherait.
3. Écrire la question comme cet utilisateur la poserait.
4. Copier **mot pour mot** une courte phrase du PDF qui contient la réponse (la preuve).
5. Noter la page **du lecteur PDF** (couverture = page 1), pas le numéro imprimé.
6. Écrire une réponse de référence de 1 à 2 phrases, tirée uniquement du texte.

## Varier les formes

- Définition, « pourquoi », « comment », chiffre précis, liste, recommandation.
- Éviter les questions auxquelles on répond par oui ou non.
- NIST 3 : mélanger identifiants précis (« What does GV-1.3-007 ask? ») et formulations libres.

## Piège : la notion qui apparaît partout

« What is prompt injection? » trouve une réponse dans plus de 20 morceaux. Avec une seule preuve,
le système serait pénalisé pour avoir trouvé un passage tout aussi valable. Deux solutions :

- **préciser la question** pour qu'un seul passage y réponde vraiment ;
- **lister plusieurs preuves acceptables**.

## Questions sans réponse

Plausibles et dans le thème, sinon le refus est trop facile. Pistes :

- réglementation absente (AI Act européen, Loi 25) ;
- chiffre que les documents ne donnent pas ;
- outil ou produit précis ;
- risque ou technique que ni le NIST ni l'OWASP ne décrivent.

**Toujours vérifier l'absence** (`grep -i "mot" corpus/morceaux.jsonl`) : les annexes OWASP
citent ATLAS, ATT&CK, CWE, AIVSS et la CSA AICM.

## Format (`questions.jsonl`, une question par ligne)

```json
{"id": "q001", "question": "...", "langue": "en", "type": "avec_reponse", "style": "reformule",
 "preuves": [{"doc": "owasp", "page": 14, "citation": "texte copié exactement"}],
 "reponse_ref": "...", "split": ""}
```

- `type` : `avec_reponse` ou `sans_reponse` (alors `"preuves": []`).
- `style` : `litteral` ou `reformule`.
- `doc` : `nist` ou `owasp`.
- `split` : laissé vide ; partage stratifié réglage/test fait plus tard, graine fixe, commité avant toute mesure.

## Règles

- Une question et sa traduction vont **dans le même lot** (réglage ou test).
- Les anciennes questions (projet précédent) servent d'idées seulement : chaque réponse doit être
  retrouvée dans les PDF officiels, avec sa citation exacte. Celles qui reposaient sur ATLAS
  (q20, q22, q24) sont à revérifier ou à transformer en questions sans réponse.
- Ne jamais regarder les résultats du système avant d'avoir figé les questions.

## Organisation

- 3 à 4 heures, en deux séances, partie par partie, 10 questions à la fois.
- Après les 10 premières : écrire `verifier_questions.py` (chaque citation doit apparaître dans un
  morceau du bon document qui couvre la bonne page).
