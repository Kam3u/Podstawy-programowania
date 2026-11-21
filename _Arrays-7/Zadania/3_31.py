# Funkcja create_2d_arr(x, y) tworzy tablicę 2D wypełnioną zerami; program tworzy i wypisuje macierz 3x5.
def create_2d_arr(x, y):
    return [[0 for _ in range(y)] for _ in range(x)]

arr = create_2d_arr(3, 5)
for row in arr:
    print(*row)
