# Funkcja f(text) rozdziela wszystkie znaki podanego tekstu myślnikiem '-'.
def f(text):
    return "-".join(text)

if __name__ == "__main__":
    print(f("University"))
    print(f("UE"))
    print(f("x"))
    print(f(""))
