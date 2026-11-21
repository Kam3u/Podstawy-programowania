# Program oblicza i wypisuje kwadraty (drugą potęgę) każdego elementu tablicy.
arr = [8, 2, 5, 1, 9]
print("Array:", *arr)
print("2nd power:", *[x**2 for x in arr])
