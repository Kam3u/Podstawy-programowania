# Zadanie 9/5.4: Obliczanie łącznej liczby godzin zajęć w semestrze zimowym ze słownika.
# Funkcja sum() zlicza wszystkie wartości liczbowe zwrócone przez metodę values().
winter_semester = {
    "math": 60,
    "programming": 30,
    "history": 15
}

total_hours = sum(winter_semester.values())
print(f"The total number of hours in the winter semester is {total_hours}")
