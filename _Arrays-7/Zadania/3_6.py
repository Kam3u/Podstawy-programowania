# Program wyznacza najmniejszą i największą wartość w tablicy bez użycia wbudowanych funkcji min/max.
arr = [-15, 8, -31, 47, -2, 19]
min_val = arr[0]
max_val = arr[0]
for x in arr:
    if x < min_val:
        min_val = x
    if x > max_val:
        max_val = x
print("Min:", min_val)
print("Max:", max_val)
