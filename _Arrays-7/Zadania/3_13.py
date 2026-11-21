# Funkcja bubblesort(array) sortuje tablicę algorytmem bąbelkowym i zwraca nową posortowaną tablicę.
def bubblesort(array):
    arr = array.copy()
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

print(bubblesort([5, 2, 9, 1, 5, 6]))
print(bubblesort([10, -3, 0, 8, 2]))
print(bubblesort([42, 17, 99, 3, 24]))
