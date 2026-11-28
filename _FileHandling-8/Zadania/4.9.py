# Zadanie 8/4.9: Odczyt it_company.csv z modułem csv i wypisanie imienia, nazwiska oraz e-maila dla 'Graphic Designer'.
# csv.DictReader() czyta każdy wiersz jako słownik z nazwami kolumn jako kluczami.
import csv

print('GRAPHIC DESIGNERS')
print('=================')

with open('it_company.csv', 'r', encoding='utf-8', newline='') as file:
    reader = csv.DictReader(file)
    for row in reader:
        if row.get('Job Title') == 'Graphic Designer':
            first_name = row.get('First Name', '')
            last_name = row.get('Last Name', '')
            email = row.get('Email', '')
            print(f"{first_name} {last_name},{email}")
