# Grille de notation manuelle

Pour chaque question, je lis la question, la réponse de référence, la réponse affichée,
puis les passages cités (dans le fichier JSON de résultats).

## Exactitude (questions avec réponse, quand le système répond)
- correcte : la réponse contient l'essentiel de la réponse de référence, sans erreur.
- partielle : une partie de l'essentiel manque, mais rien n'est faux.
- fausse : au moins une affirmation est fausse ou contredit la référence.
- refus : le système a refusé alors que la réponse était dans le corpus (fausse abstention).

## Fidélité (seulement quand le système répond)
- oui : chaque affirmation de la réponse est appuyée par un passage cité.
- non : au moins une affirmation ne figure dans aucun passage cité, même si elle est vraie
  (le modèle a répondu de mémoire).

## Refus correct (toutes les questions)
- oui : question sans réponse → refus ; question avec réponse → pas de refus.
- non : refus à tort, ou réponse à une question sans réponse.

## Règles
- Je note la réponse affichée, pas la réponse brute du modèle.
- Un refus imposé par le contrôle compte comme un refus.
- En cas de doute entre deux notes, je prends la plus sévère et j'explique dans le commentaire.

## Valeurs autorisées
- exactitude : correcte, partielle, fausse, refus, ou « s.o. » (question sans réponse).
- fidele : oui, non, ou « s.o. » (le système a refusé).
- refus_correct : oui, non.
