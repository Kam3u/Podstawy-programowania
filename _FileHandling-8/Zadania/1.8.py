# Zadanie 8/1.8: Wypisywanie tekstu z pliku pets.txt oraz zliczanie wszystkich słów.
# split() dzieli każdą linię po białych znakach na listę słów, a len() zwraca ich liczbę w danym wierszu.
total_words = 0

with open('pets.txt', 'r', encoding='utf-8') as file:
    for line in file:
        print(line, end="")
        words = line.split()
        total_words += len(words)

print()
print('Number of words:', total_words)
