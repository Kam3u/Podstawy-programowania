# Zadanie 9/5.6: Łączenie dwóch słowników (basic_data i advanced_data) w jeden słownik person.
# Operator | (lub update()) łączy pary klucz-wartość z obu słowników w nową strukturę.
basic_data = {
    "name": "Barbara",
    "age": 21
}

advanced_data = {
    "status": "student",
    "married": False,
    "interest": ["reading", "swimming"]
}

person = basic_data | advanced_data
for key, value in person.items():
    print(f"{key}: {value}")
