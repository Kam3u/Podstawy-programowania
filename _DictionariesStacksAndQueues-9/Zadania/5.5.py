# Zadanie 9/5.5: Zliczanie wystąpień każdego słowa w akapicie z użyciem słownika.
# split() rozbija tekst na słowa, a słownik przechowuje licznik każdego słowa.
paragraph = "cat dog mouse cat rat cat mouse"
word_counts = {}

for word in paragraph.split():
    if word in word_counts:
        word_counts[word] += 1
    else:
        word_counts[word] = 1

for word, count in word_counts.items():
    print(f"{word}: {count}")
