# Zadanie 9/1.7: Wypisywanie stanów magazynowych produktów i ich łącznej liczby w sklepie.
# Iterujemy po wartościach słownika (.values()) lub parach (.items()), sumując ilości sztuk.
store_products = {
    'Laptop': 15,
    'Desktop PC': 10,
    'Monitor': 25,
    'Keyboard': 50,
    'Mouse': 60,
    'External Hard Drive': 30,
    'Printer': 12,
    'Router': 20,
    'USB Flash Drive': 100,
    'Graphics Card': 8
}

total_quantity = 0
for product, quantity in store_products.items():
    print(f"{product}: {quantity}")
    total_quantity += quantity

print("Total number of products in the store:", total_quantity)
