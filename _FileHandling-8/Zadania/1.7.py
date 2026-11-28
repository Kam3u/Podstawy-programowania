# Zadanie 8/1.7: Obliczanie łącznej liczby zaparkowanych aut z pliku car_park.txt.
# splitlines() rozbija tekst na linie, a int(line.strip()) zamienia każdy wpis na liczbę całkowitą do sumowania.
def read_from_file(name):
    with open(name, 'r', encoding='utf-8') as file:
        content = file.read()
    return content


file_content = read_from_file('car_park.txt')
file_lines = file_content.splitlines()

total = 0
for line in file_lines:
    if line.strip():
        total += int(line.strip())

print('Total cars parked:', total)
