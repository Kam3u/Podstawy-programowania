# Zadanie 9/5.17: Odczyt listy słowników z pliku cities.json i wypisanie informacji o miastach.
# Zagnieżdżona pętla for przechodzi po każdym mieście z listy i wypisuje jego pola z zachowaniem polskich znaków (UTF-8).
import json

with open('cities.json', 'r', encoding='utf-8') as file:
    data = json.load(file)

for city in data:
    for key, value in city.items():
        print(key, ':', value)
    print()
