# Funkcja f(amount_to_pay) oblicza minimalną liczbę monet (5, 2, 1 PLN) do wypłaty kwoty.
def f(amount_to_pay):
    coins = 0
    for c in [5, 2, 1]:
        coins += amount_to_pay // c
        amount_to_pay %= c
    return coins

if __name__ == "__main__":
    print(f(23))
    print(f(8))
    print(f(2))
    print(f(0))
