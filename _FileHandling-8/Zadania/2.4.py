# Zadanie 8/2.4: Zapisywanie do pliku software_engineer.txt wierszy z it_company.csv dla 'Software Engineer'.
# Dwa zagnieżdżone menedżery kontekstu 'with' pozwalają jednocześnie czytać plik wejściowy i pisać do wyjściowego.
employees_file = 'it_company.csv'
position_file = 'software_engineer.txt'
job_title = 'Software Engineer'

with open(employees_file, 'r', encoding='utf-8') as src, open(position_file, 'w', encoding='utf-8') as dst:
    for line in src:
        if job_title in line:
            dst.write(line)

print(f"Filtered employees saved to {position_file}.")
