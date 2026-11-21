# Rekurencyjna funkcja power(x, n) oblicza potęgę x^n; program oblicza 5^3.
def power(x, n):
    if n == 0:
        return 1
    return x * power(x, n - 1)

if __name__ == "__main__":
    print(power(5, 3))
