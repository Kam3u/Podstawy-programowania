# Funkcja f(binary_number) sprawdza, czy napis składa się wyłącznie z cyfr '0' i '1'.
def f(binary_number):
    return len(binary_number) > 0 and all(ch in ('0', '1') for ch in binary_number)

if __name__ == "__main__":
    print(f("101101"))
    print(f("1311a10100"))
