# Zadanie 8/4.10: Filtrowanie produktów z clothing.csv, których cena jest < 60 oraz stan magazynowy < 40.
# csv.DictReader() ułatwia odczyt kolumn po nazwach i konwersję wartości na liczby (float/int).
import csv

with open('clothing.csv', 'r', encoding='utf-8', newline='') as file:
    reader = csv.DictReader(file)
    for row in reader:
        price = float(row['Price'])
        stock = int(row['Stock'])
        if price < 60 and stock < 40:
            print(row)
