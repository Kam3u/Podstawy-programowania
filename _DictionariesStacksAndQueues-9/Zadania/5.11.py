# Zadanie 9/5.11: Zliczanie głosów oddanych na osoby i zapisywanie wyników w pliku voting.json.
# json.load() wczytuje istniejące głosy, a json.dump() zapisuje zaktualizowany słownik w formacie JSON.
import json
import os

voting_file = 'voting.json'

if os.path.exists(voting_file):
    with open(voting_file, 'r', encoding='utf-8') as file:
        votes = json.load(file)
else:
    votes = {}

person_name = input('Name of the person you are voting for: ').strip()
if person_name in votes:
    votes[person_name] += 1
else:
    votes[person_name] = 1

with open(voting_file, 'w', encoding='utf-8') as file:
    json.dump(votes, file, indent=4, ensure_ascii=False)

print("Vote recorded.")
