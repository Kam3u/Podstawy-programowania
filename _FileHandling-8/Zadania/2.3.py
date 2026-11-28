# Zadanie 8/2.3: Kopiowanie zawartości pliku healthy_lifestyle.txt do copy_healthy_lifestyle.txt.
# Najpierw odczytujemy cały tekst z pliku źródłowego ('r'), a następnie zapisujemy go do pliku docelowego ('w').
original_file = 'healthy_lifestyle.txt'
target_file = 'copy_healthy_lifestyle.txt'

with open(original_file, 'r', encoding='utf-8') as source:
    content = source.read()

with open(target_file, 'w', encoding='utf-8') as target:
    target.write(content)

print(f"Copied {original_file} to {target_file}.")
