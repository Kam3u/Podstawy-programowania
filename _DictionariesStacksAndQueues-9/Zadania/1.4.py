# Zadanie 9/1.4: Operacje odczytu, modyfikacji i dodawania elementów w zagnieżdżonym słowniku.
# Słownik może przechowywać różne typy wartości: napisy, liczby, wartości logiczne, listy oraz inne słowniki.
person = {
    "name": "Marek",
    "surname": "Banach",
    "age": 25,
    "hobby": ["swimming", "excursions"],
    "married": True,
    "phone": {"landline": "123444321", "mobile": "777888999"}
}

print("Name:", person["name"])
print("Hobby:", person["hobby"])
print("Entire dictionary:", person)

person["surname"] = "Nowak"
person["married"] = not person["married"]
person["gender"] = "male"
person["hobby"].append("bicycle")
person["phone"]["work"] = "313131444"

for key, value in person.items():
    print(f"{key} : {value}")
