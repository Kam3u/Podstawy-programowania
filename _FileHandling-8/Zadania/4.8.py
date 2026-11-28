# Zadanie 8/4.8: Wypisywanie z pliku files.txt tylko nazw plików z rozszerzeniem o długości 4 znaków (np. .html).
# Wyrażenie regularne \.[A-Za-z0-9]{3}$ dopasowuje kropkę oraz dokładnie 3 znaki rozszerzenia (łącznie 4 znaki).
import re

with open('files.txt', 'r', encoding='utf-8') as file:
    for line in file:
        filename = line.strip()
        if re.search(r'\.[A-Za-z0-9]{3}$', filename):
            print(filename)
