# Program wypełnia tablicę 5x5 tabliczką mnożenia za pomocą zagnieżdżonych pętli i wypisuje wynik.
arr = [[0, 0, 0, 0, 0] for _ in range(5)]

for i in range(5):
    for j in range(5):
        arr[i][j] = (i + 1) * (j + 1)

for row in arr:
    print(" ".join(f"{x:2}" for x in row))
