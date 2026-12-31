"""Affiche 20 morceaux tirés au hasard pour les relire."""
import json
import random

random.seed(42)
with open("corpus/morceaux.jsonl", encoding="utf-8") as f:
    morceaux = [json.loads(ligne) for ligne in f]

for m in random.sample(morceaux, 20):
    print(f"\n=== {m['id']} | {m['section']} | p. {m['page_debut']}-{m['page_fin']} | {m['mots']} mots")
    print(m["texte"])