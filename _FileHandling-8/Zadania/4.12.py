# Zadanie 8/4.12: Rozdzielanie książek z books.csv do osobnych plików według gatunku z podziałem na funkcje.
# Funkcje wczytują dane CSV, grupują rekordy po gatunku i zapisują do dedykowanych plików tekstowych.
import csv

GENRE_FILES = {
    'Fantasy': 'books_fantasy.txt',
    'Historical': 'books_historical.txt',
    'Romance': 'books_romance.txt',
    'Classic': 'books_classic.txt'
}


def load_books_by_genre(csv_filename):
    grouped = {genre: [] for genre in GENRE_FILES}
    with open(csv_filename, 'r', encoding='utf-8', newline='') as file:
        reader = csv.DictReader(file)
        for row in reader:
            genre = row.get('Genre', '').strip()
            if genre in grouped:
                line = ", ".join(f"{k}: {v}" for k, v in row.items())
                grouped[genre].append(line)
    return grouped


def save_genre_files(grouped_books):
    for genre, target_file in GENRE_FILES.items():
        with open(target_file, 'w', encoding='utf-8') as out:
            for book_line in grouped_books.get(genre, []):
                out.write(f"{book_line}\n")


books_by_genre = load_books_by_genre('books.csv')
save_genre_files(books_by_genre)
print("Books have been exported by genre.")
