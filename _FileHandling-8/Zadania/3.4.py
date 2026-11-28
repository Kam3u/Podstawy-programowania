# Zadanie 8/3.4: Obliczanie łącznej wartości wydatków z raportu w pliku report.txt za pomocą wyrażeń regularnych.
# re.findall() znajduje wszystkie dopasowania wzorca liczbowego w tekście, a float() sumuje ich wartości.
import re

email_file = 'report.txt'

with open(email_file, 'r', encoding='utf-8') as file:
    email = file.read()

pattern = r'\d+(?:\.\d+)?'
amounts = re.findall(pattern, email)

total = 0.0
for amount in amounts:
    total += float(amount)

print(f"Total purchases: {total:.2f}")
