# Zadanie 9/5.19: Podsumowanie rezerwacji hotelowych z pliku reservations.json podzielone na funkcje.
# Funkcje liczą liczbę pokoi, liczbę rezerwacji opłaconych/nieopłaconych oraz ich łączną wartość kwotową.
import json


def load_reservations(file_name):
    with open(file_name, 'r', encoding='utf-8') as file:
        return json.load(file)


def summarize_reservations(reservations):
    num_rooms = len(reservations)
    paid_count = 0
    unpaid_count = 0
    paid_total = 0.0
    unpaid_total = 0.0

    for res in reservations:
        amount = float(res.get('price', res.get('amount', 0)))
        if res.get('paid') is True:
            paid_count += 1
            paid_total += amount
        else:
            unpaid_count += 1
            unpaid_total += amount

    return {
        "num_rooms": num_rooms,
        "paid_count": paid_count,
        "unpaid_count": unpaid_count,
        "paid_total": paid_total,
        "unpaid_total": unpaid_total
    }


reservations_data = load_reservations('reservations.json')
summary = summarize_reservations(reservations_data)

print("Number of rooms:", summary["num_rooms"])
print("Number of paid reservations:", summary["paid_count"])
print("Number of unpaid reservations:", summary["unpaid_count"])
print(f"Total value of paid reservations: {summary['paid_total']:.2f}")
print(f"Total value of unpaid reservations: {summary['unpaid_total']:.2f}")
