# Funkcja f(detector) sprawdza, czy w pomieszczeniu przebywały jednocześnie co najmniej 3 osoby.
def f(detector):
    count = 0
    for ch in detector:
        if ch == '+':
            count += 1
            if count >= 3:
                return True
        elif ch == '-':
            count -= 1
    return False

if __name__ == "__main__":
    print(f("+-+++-+---"))
    print(f("+-+-+-+-"))
    print(f("+-++-+--"))
    print(f("+-++-++-+---"))
