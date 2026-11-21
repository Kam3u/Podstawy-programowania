# Rekurencyjna funkcja sum_natural(n) oblicza sumę liczb naturalnych od 1 do n; test dla n = 10.
def sum_natural(n):
    if n <= 1:
        return n
    return n + sum_natural(n - 1)

if __name__ == "__main__":
    print(sum_natural(10))
