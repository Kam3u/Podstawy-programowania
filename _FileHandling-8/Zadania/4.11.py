# Zadanie 8/4.11: Obliczanie, wypisywanie i zapisywanie liczb 1..100 oraz ich 2. i 3. potęgi do pliku.
# Pętla for generuje kolejne liczby, a zapis do pliku z \n tworzy format CSV (liczba,kwadrat,sześcian).
output_file = 'powers.txt'

with open(output_file, 'w', encoding='utf-8') as file:
    for n in range(1, 101):
        line = f"{n},{n**2},{n**3}"
        print(line)
        file.write(f"{line}\n")
