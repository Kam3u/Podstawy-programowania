# Funkcja f(n) zwraca połączony napis kolejnych liczb naturalnych od 1 do n.
def f(n):
    return "".join(str(i) for i in range(1, n + 1))

if __name__ == "__main__":
    print(f(11))
    print(f(4))
