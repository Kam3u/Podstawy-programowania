# Rekurencyjna funkcja factorial(n) oblicza silnię liczby n; program wypisuje wynik dla n = 5.
def factorial(n):
    if n == 0 or n == 1:
        return 1
    if n > 1:
        return n * factorial(n - 1)

if __name__ == "__main__":
    print(factorial(5))
