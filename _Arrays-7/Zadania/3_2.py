# Program tworzy różne tablice 1D i 2D (w tym losowe i wypełnione zerami/wartościami logicznymi) oraz wypisuje ich zawartość.
import random

arr1 = [3, 7, 1, 0, 4]
arr2 = [[2, 3], [7, 1], [0, 4]]
arr3 = [7 for i in range(5)]
arr4 = [i for i in range(1, 10)]
arr5 = [i * 2 for i in range(1, 10)]
arr6 = [random.randint(1, 20) for i in range(10)]
arr7 = [[] for i in range(5)]
arr8 = [[1 for i in range(2)] for j in range(4)]
arr9 = [[random.randint(1, 20) for i in range(3)] for j in range(5)]
arr10 = [4, 0, 3]
arr11 = [0 for _ in range(15)]
arr12 = [i for i in range(1, 31)]
arr13 = [random.randint(0, 1) for _ in range(20)]
arr14 = [[False for _ in range(2)] for _ in range(5)]

for idx, a in enumerate([arr1, arr2, arr3, arr4, arr5, arr6, arr7, arr8, arr9, arr10, arr11, arr12, arr13, arr14], 1):
    print(f"arr{idx}:", a)
