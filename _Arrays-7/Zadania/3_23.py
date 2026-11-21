# Program sprawdza, czy pierwsza tablica jest podzbiorem drugiej tablicy.
arr1 = [2, 5, 8]
arr2 = [1, 2, 3, 5, 7, 8, 9]
is_subset = all(x in arr2 for x in arr1)
print("Is subset:", is_subset)
