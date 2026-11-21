# Program oblicza średnią arytmetyczną elementów tablicy za pomocą pętli while.
arr = [15, 8, 31, 47, 2, 19]
total = 0
i = 0
while i < len(arr):
    total += arr[i]
    i += 1
print("Array:", *arr)
print("Arithmetic mean:", total / len(arr))
