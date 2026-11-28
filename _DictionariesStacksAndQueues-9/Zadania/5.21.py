# Zadanie 9/5.21: Zapisywanie opisu ulubionej książki lub filmu (min. 5 kluczy) do pliku favourite.json.
# Tworzymy słownik z polami opisowymi i zapisujemy go na dysku funkcją json.dump().
import json

favourite_movie = {
    "title": "The Matrix",
    "director": "The Wachowskis",
    "year": 1999,
    "genre": "Sci-Fi",
    "rating": 8.7
}

with open("favourite.json", "w", encoding="utf-8") as file:
    json.dump(favourite_movie, file, indent=4, ensure_ascii=False)

print("Saved favourite movie to favourite.json.")
