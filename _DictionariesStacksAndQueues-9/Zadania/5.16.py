# Zadanie 9/5.16: Odczyt obiektu JSON z pliku computer.json i wypisanie wszystkich par klucz-wartość.
# json.load() zamienia zawartość pliku JSON na słownik Pythona, po którym iterujemy metodą items().
import json

with open('computer.json', 'r', encoding='utf-8') as file:
    data = json.load(file)

for key, value in data.items():
    print(key, ':', value)
