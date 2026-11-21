# Program wypisuje elementy unikalne (występujące w tablicy dokładnie jeden raz).
arr = [2, 3, 2, 5, 8, 1, 9, 8]
unique = [x for x in arr if arr.count(x) == 1]
print("Array:", *arr)
print("Unique elements:", *unique)
