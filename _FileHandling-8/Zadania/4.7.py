# Zadanie 8/4.7: Zliczanie samogłosek w tekście wprowadzonym z klawiatury za pomocą wyrażeń regularnych.
# re.findall() z klasą znaków [aeiouyAEIOUY] zwraca listę wszystkich znalezionych samogłosek, a len() liczy je.
import re

text = input('Enter text: ')
vowels = re.findall(r'[aeiouyAEIOUY]', text)
print(f'Number of vowels: {len(vowels)}')
