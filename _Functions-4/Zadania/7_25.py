# Funkcja f(x, y) sumuje liczby z przedziału <x, y> podzielne przez 2 i 3, ale niepodzielne przez 4.
def f(x, y):
    return sum(n for n in range(x, y + 1) if n % 2 == 0 and n % 3 == 0 and n % 4 != 0)

if __name__ == "__main__":
    print(f(1, 20))
    print(f(10, 30))
