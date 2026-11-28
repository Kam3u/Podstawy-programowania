# Zadanie 8/1.3: Otwieranie i odczyt pliku tekstowego w bloku 'with' (tryb 'r').
# open(nazwa, 'r') otwiera plik do odczytu, a 'with' automatycznie go zamyka po zakończeniu bloku.
with open('example.txt', 'r', encoding='utf-8') as file:
    content = file.read()

print(content)
