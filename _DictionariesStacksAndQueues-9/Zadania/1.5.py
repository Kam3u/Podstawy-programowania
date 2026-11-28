# Zadanie 9/1.5: Lista słowników z nazwami państw i liczbą ludności wypisana w formie tabeli.
# Każdy element listy to osobny słownik, z którego odczytujemy pola 'name' oraz 'population'.
countries = [
    {"name": "Poland", "population": 38000000},
    {"name": "Germany", "population": 83000000},
    {"name": "France", "population": 68000000},
    {"name": "Spain", "population": 48000000},
    {"name": "Italy", "population": 59000000}
]

print(f"{'COUNTRY':<10} {'POPULATION'}")
for country in countries:
    print(f"{country['name']:<10} {country['population']}")
