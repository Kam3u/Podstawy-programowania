# Moduł analizujący tekst: word_count (liczba słów), words_longest_to_shortest i words_alphabetical.
def word_count(text):
    return len(text.split())

def words_longest_to_shortest(text):
    return sorted(text.split(), key=len, reverse=True)

def words_alphabetical(text):
    return sorted(text.split(), key=str.lower)
