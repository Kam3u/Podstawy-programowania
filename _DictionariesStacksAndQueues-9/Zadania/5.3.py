# Zadanie 9/5.3: Słownik tłumaczący słowa z języka angielskiego na polski.
# Odwołanie przez get() pozwala bezpiecznie zwrócić komunikat, gdy słowa nie ma w słowniku.
translations = {
    'computer': 'komputer',
    'mouse': 'myszka',
    'keyboard': 'klawiatura',
    'printer': 'drukarka'
}

word = input('Enter English word: ').strip().lower()
translation = translations.get(word)

if translation:
    print(f"Translation: {translation}")
else:
    print("Translation is unavailable.")
