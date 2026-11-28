# Zadanie 9/5.18: Wypisywanie danych o psach młodszych niż 5 lat z pliku dogs.json.
# Wczytujemy listę rekordów z JSON-a i filtrujemy te, których wiek jest mniejszy niż 5.
import json

with open('dogs.json', 'r', encoding='utf-8') as file:
    dogs = json.load(file)

for dog in dogs:
    if dog.get('age', 0) < 5:
        print(dog)
