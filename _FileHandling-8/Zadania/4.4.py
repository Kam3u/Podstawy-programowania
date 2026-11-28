# Zadanie 8/4.4: Wyświetlanie zawartości pliku it_company.csv porcjami po 5 linii z pauzą na klawisz Enter.
# input() zatrzymuje program do naciśnięcia Enter, a enumerate() pomaga liczyć kolejne linie pliku.
file_name = 'it_company.csv'

with open(file_name, 'r', encoding='utf-8') as file:
    for line_number, line in enumerate(file, start=1):
        print(line, end="")
        if line_number % 5 == 0:
            input('Press Enter key...')
