# Zadanie 9/5.8: Obliczanie łącznego kosztu koszyka zakupowego na podstawie cennika i ilości sztuk.
# Dla każdego produktu w koszyku mnożymy jego cenę ze słownika prices przez liczbę sztuk w cart.
prices = {'milk': 1.49, 'butter': 2.09, 'juice': 1.19, 'bread': 1.99}
cart = {'juice': 3, 'bread': 1, 'milk': 2}

total_cost = 0.0
for item, quantity in cart.items():
    total_cost += prices[item] * quantity

print(f"Total cost: {total_cost:.2f}")
