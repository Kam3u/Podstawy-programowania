# Zadanie 8/2.1: Zapisywanie informacji o filmie do pliku tekstowego w trybie 'w'.
# Tryb 'w' tworzy nowy plik lub nadpisuje istniejący, a write() zapisuje tekst wraz ze znakiem nowej linii \n.
movie_title = "Inception"
director = "Christopher Nolan"
lead_actor = "Leonardo DiCaprio"

file_name = 'movie_details.txt'

with open(file_name, 'w', encoding='utf-8') as file:
    file.write(f"Movie Title: {movie_title}\n")
    file.write(f"Director: {director}\n")
    file.write(f"Lead Actor: {lead_actor}\n")

print(f"Movie details have been written to {file_name}.")
