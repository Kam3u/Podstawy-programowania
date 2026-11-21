# Funkcja f(product_code) weryfikuje cyfrę kontrolną 4-cyfrowego kodu produktu (reszta z sumy 3 cyfr mod 7).
def f(product_code):
    if len(product_code) != 4 or not product_code.isdigit():
        return False
    digits = [int(d) for d in product_code]
    return sum(digits[:3]) % 7 == digits[3]

if __name__ == "__main__":
    print(f("1082"))
    print(f("2035"))
    print(f("1114"))
    print(f("7071"))
