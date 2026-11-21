# Funkcja flatten(arr2d) spłaszcza tablicę dwuwymiarową do tablicy jednowymiarowej dla trzech zestawów danych.
def flatten(arr2d):
    return [item for row in arr2d for item in row]

a1 = [[2, 3], [1, 5]]
a2 = [[5, 0, 3, 7, 5], [9, 0, 9, 1, 2]]
a3 = [[2, 1], [3, 5], [7, 4], [2, 6]]

for a in [a1, a2, a3]:
    print(flatten(a))
