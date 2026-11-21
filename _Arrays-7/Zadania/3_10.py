# Funkcja star(n) zwraca n gwiazdek; program rysuje wykres słupkowy z gwiazdek dla wartości z tablicy.
def star(n):
    return "*" * n

arr = [2, 6, 4, 9, 7]
for x in arr:
    print(f"{x}: {star(x)}")
