# Zadanie 8/2.2: Zapisywanie posortowanej alfabetycznie listy 7 cudów świata do pliku.
# sorted() zwraca posortowaną listę bez zmiany oryginału, a pętla zapisuje każdy element w osobnej linii.
seven_wonders = [
    "Great Wall of China",
    "Petra",
    "Christ the Redeemer",
    "Machu Picchu",
    "Chichen Itza",
    "Roman Colosseum",
    "Taj Mahal"
]

file_name = 'seven_wonders.txt'
sorted_wonders = sorted(seven_wonders)

with open(file_name, 'w', encoding='utf-8') as file:
    for item in sorted_wonders:
        file.write(f"{item}\n")

print(f"Saved {len(sorted_wonders)} wonders to {file_name}.")
