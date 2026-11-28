# Zadanie 8/4.3: Bezpieczny odczyt pliku z użyciem bloku try-except na wypadek braku pliku.
# Gdy open() zgłosi FileNotFoundError, blok except przechwytuje błąd i wypisuje komunikat bez przerywania programu.
file_name = 'non_existent_file.txt'

try:
    with open(file_name, 'r', encoding='utf-8') as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print(f"Error: File '{file_name}' was not found.")
