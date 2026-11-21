# Funkcja f(number) zwraca sumę cyfr, które powtarzają się w liczbie więcej niż jeden raz.
def f(number):
    s = str(abs(number))
    return sum(int(d) for d in s if s.count(d) > 1)

if __name__ == "__main__":
    print(f(1027))
    print(f(230335))
    print(f(513553007))
