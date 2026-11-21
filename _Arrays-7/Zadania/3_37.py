# Funkcja transpose_matrix(m) transponuje macierz, a print_matrix(m) wypisuje wyniki dla trzech przykładów.
def transpose_matrix(m):
    if not isinstance(m[0], list):
        return [[x] for x in m]
    return [[m[r][c] for r in range(len(m))] for c in range(len(m[0]))]

def print_matrix(m):
    for row in m:
        print(*row)
    print()

m1 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
m2 = [[1, 2, 3, 4, 5], [6, 7, 8, 9, 0]]
m3 = [5, 6, 7, 8]

for m in [m1, m2, m3]:
    print_matrix(transpose_matrix(m))
