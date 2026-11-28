# Zadanie 9/5.9: Zliczanie pojazdów z poszczególnych województw na podstawie vehicle.txt i province.csv.
# Łączymy skrót (pierwsza litera rejestracji) z nazwą województwa i zliczamy wystąpienia w słowniku.
import csv

code_to_province = {}
province_counts = {}

with open('province.csv', 'r', encoding='utf-8', newline='') as csv_file:
    reader = csv.reader(csv_file)
    for row in reader:
        if len(row) >= 2:
            letter = row[0].strip()
            province_name = row[1].strip()
            code_to_province[letter] = province_name
            province_counts[province_name] = 0

with open('vehicle.txt', 'r', encoding='utf-8') as veh_file:
    for line in veh_file:
        reg = line.strip()
        if reg:
            first_char = reg[0]
            if first_char in code_to_province:
                prov = code_to_province[first_char]
                province_counts[prov] += 1

for prov, count in province_counts.items():
    print(f"{prov}: {count}")
