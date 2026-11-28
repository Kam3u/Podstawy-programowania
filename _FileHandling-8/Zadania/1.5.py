# Zadanie 8/1.5: Wypisywanie ponumerowanej listy krajów z pliku countries.txt.
# strip() usuwa zbędne białe znaki (np. znak nowej linii \n) na końcach wiersza, a enumerate() numeruje elementy.
with open('countries.txt', 'r', encoding='utf-8') as file:
    for index, line in enumerate(file, start=1):
        print(f"{index}. {line.strip()}")
