# Zadanie 9/1.8: Obliczanie wartości koszyka przed i po 10% obniżce cen w słowniku.
# round(price * 0.9, 2) obniża każdą cenę o 10% i zaokrągla do dwóch miejsc po przecinku.
price_list = {
    'T-shirt': 19.99,
    'Jeans': 49.99,
    'Jacket': 89.99,
    'Sneakers': 59.99,
    'Hat': 15.99
}

print("Prices before discount:")
total_before = 0
for item, price in price_list.items():
    print(f"{item}: {price:.2f}")
    total_before += price
print(f"Total value before discount: {total_before:.2f}")

for item in price_list:
    price_list[item] = round(price_list[item] * 0.90, 2)

print("\nPrices after 10% discount:")
total_after = 0
for item, price in price_list.items():
    print(f"{item}: {price:.2f}")
    total_after += price
print(f"Total value after discount: {total_after:.2f}")
