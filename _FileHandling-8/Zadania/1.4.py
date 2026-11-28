# Zadanie 8/1.4: Wypisywanie zawartości pliku linia po linii bez podwójnych pustych linii.
# Parametr end="" w print() zapobiega dodawaniu dodatkowego znaku nowej linii, gdy linia z pliku już go ma.
with open('countries.txt', 'r', encoding='utf-8') as file:
    for line in file:
        print(line, end="")
