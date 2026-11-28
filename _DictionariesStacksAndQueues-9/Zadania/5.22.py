# Zadanie 9/5.22: Wczytywanie danych produktu z klawiatury z zachowaniem typów (str, float, bool) do product.json.
# Konwertujemy cenę na float, a odpowiedź yes/no na wartość logiczną bool przed zapisem do JSON-a.
import json

name = input("Enter product name: ").strip()
price = float(input("Enter product price: "))
paid_input = input("Is it paid? (yes/no): ").strip().lower()
paid = paid_input in ("yes", "y", "true", "1")

product = {
    "name": name,
    "price": round(price, 2),
    "paid": paid
}

with open("product.json", "w", encoding="utf-8") as file:
    json.dump(product, file, indent=4, ensure_ascii=False)

print("Product saved to product.json.")
