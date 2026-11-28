# Zadanie 9/5.7: Porównywanie średnich cen hoteli w Krakowie i Sopocie za pomocą dedykowanych funkcji.
# hotel_list() buduje ciąg nazw oddzielonych przecinkiem, a avg_price() liczy zaokrągloną średnią cen.
hotels_in_Krakow = [
    {"name": "Sky", "price": 320.00},
    {"name": "Metropol", "price": 480.00},
    {"name": "New Port", "price": 420.00},
    {"name": "Aparthotel", "price": 390.00}
]

hotels_in_Sopot = [
    {"name": "Focus", "price": 510.00},
    {"name": "Aqua", "price": 345.00},
    {"name": "La Boutique", "price": 390.00},
    {"name": "Marina", "price": 410.00}
]


def hotel_list(hotels):
    return ",".join(hotel["name"] for hotel in hotels)


def avg_price(hotels):
    total = sum(hotel["price"] for hotel in hotels)
    return round(total / len(hotels))


krakow_avg = avg_price(hotels_in_Krakow)
sopot_avg = avg_price(hotels_in_Sopot)

print(f"Hotels in Krakow: {hotel_list(hotels_in_Krakow)}")
print(f"Average hotel price in Krakow: {krakow_avg}")
print(f"Hotels in Sopot: {hotel_list(hotels_in_Sopot)}")
print(f"Average hotel price in Sopot: {sopot_avg}")

if krakow_avg < sopot_avg:
    cheaper = "Krakow"
elif sopot_avg < krakow_avg:
    cheaper = "Sopot"
else:
    cheaper = "Krakow and Sopot (equal average)"

print(f"Cheaper hotels in: {cheaper}")
