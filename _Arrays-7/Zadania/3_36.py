# Funkcja identity_matrix(n) tworzy macierz jednostkową, a print_matrix(m) wypisuje ją dla rozmiarów 3, 5 i 8.
def identity_matrix(n):
    return [[1 if i == j else 0 for j in range(n)] for i in range(n)]

def print_matrix(m):
    for row in m:
        print(*row)
    print()

for size in [3, 5, 8]:
    print_matrix(identity_matrix(size))
