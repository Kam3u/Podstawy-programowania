# Zadanie 8/1.9: Wypisywanie ponumerowanej listy pracowników na stanowisku 'Software Engineer'.
# Operator 'in' sprawdza, czy nazwa stanowiska występuje w danym wierszu pliku CSV.
file_name = 'it_company.csv'
job_title = 'Software Engineer'
counter = 0

with open(file_name, 'r', encoding='utf-8') as file:
    for line in file:
        if job_title in line:
            counter += 1
            print(f"{counter}. {line.strip()}")
