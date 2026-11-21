# Program wypisuje zawartość dwuwymiarowej tablicy 2x4 w wierszach i kolumnach.
arr = [
    [1, 2, 3, 4],
    [5, 6, 7, 8]
]
for row in arr:
    print(*row)
