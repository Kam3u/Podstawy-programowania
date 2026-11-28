# Zadanie 8/4.6: Zliczanie liczby linii, znaków i słów w wskazanym pliku z obsługą błędów try-except.
# splitlines() zlicza linie, len(content) daje liczbę znaków, a split() dzieli tekst na słowa.
file_name = input('File name: ')

try:
    with open(file_name, 'r', encoding='utf-8') as file:
        content = file.read()

    num_lines = len(content.splitlines())
    num_chars = len(content)
    num_words = len(content.split())

    print(f'Number of lines: {num_lines}')
    print(f'Number of characters: {num_chars}')
    print(f'Number of words: {num_words}')
except FileNotFoundError:
    print(f"File '{file_name}' does not exist.")
