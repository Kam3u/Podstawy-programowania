# Funkcja f(password) sprawdza, czy hasło ma co najmniej 6 znaków i nie zawiera powtarzających się znaków.
def f(password):
    return len(password) >= 6 and len(set(password)) == len(password)

if __name__ == "__main__":
    print(f("ax15"))
    print(f("book123"))
    print(f("A2water3"))
    print(f("qwerty"))
    print(f(""))
