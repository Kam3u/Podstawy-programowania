# Zadanie 9/5.23: Wyświetlanie 10 ostatnich notowań kursu EUR z pliku euro.json w formacie tabelarycznym.
# Odczytujemy strukturę z euro.json (obsługując zarówno format NBP {'rates': [...]}, jak i prostą listę wpisów).
import json

with open("euro.json", "r", encoding="utf-8") as file:
    raw_data = json.load(file)

if isinstance(raw_data, dict) and "rates" in raw_data:
    rates = raw_data["rates"][-10:]
elif isinstance(raw_data, list):
    rates = raw_data[-10:]
else:
    rates = []

print(f"{'Date':<15} {'Buying Rate':<15} {'Selling Rate':<15}")
print("=" * 45)

for entry in rates:
    date = entry.get("effectiveDate") or entry.get("date", "")
    bid = entry.get("bid") if "bid" in entry else entry.get("buying_rate", "")
    ask = entry.get("ask") if "ask" in entry else entry.get("selling_rate", "")
    print(f"{str(date):<15} {str(bid):<15} {str(ask):<15}")
