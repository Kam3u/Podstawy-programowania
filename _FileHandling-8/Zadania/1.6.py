# Zadanie 8/1.6: Wczytywanie całego pliku i wypisywanie linii posortowanych alfabetycznie.
# read_from_file() zwraca tekst pliku, splitlines() dzieli go na listę wierszy, a sorted() sortuje ją rosnąco.
def read_from_file(name):
    with open(name, 'r', encoding='utf-8') as file:
        content = file.read()
    return content


file_content = read_from_file('countries.txt')
file_lines = file_content.splitlines()

for line in sorted(file_lines):
    print(line)
