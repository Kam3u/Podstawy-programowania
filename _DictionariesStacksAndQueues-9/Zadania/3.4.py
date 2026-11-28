# Zadanie 9/3.4: Zamiana liczby naturalnej na postać binarną z wykorzystaniem stosu.
# Kolejne reszty z dzielenia przez 2 odkładamy na stos, a po zdemontowaniu wypisujemy w odwrotnej kolejności.
number = int(input("Natural number: "))
n = number
stack = []

if n == 0:
    stack.append(0)
else:
    while n > 0:
        remainder = n % 2
        stack.append(remainder)
        n = n // 2

binary_str = ""
while len(stack) > 0:
    binary_str += str(stack.pop())

print(f"Binary number: {binary_str}")
