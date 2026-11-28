# Zadanie 9/5.13: Kalkulator wyrażeń w Odwrotnej Notacji Polskiej (RPN) oparty na stosie.
# Liczby trafiają na stos, operatory (+, -, *, /) zdejmują dwie wartości i odkładają wynik, a '=' drukuje wynik.
stack = []

print("Enter RPN tokens (numbers, +, -, *, /, or =):")
while True:
    token = input("> ").strip()
    if token == '=':
        if stack:
            print("Result:", stack.pop())
        break
    elif token in ('+', '-', '*', '/'):
        if len(stack) < 2:
            print("Not enough operands on stack.")
            continue
        b = stack.pop()
        a = stack.pop()
        if token == '+':
            stack.append(a + b)
        elif token == '-':
            stack.append(a - b)
        elif token == '*':
            stack.append(a * b)
        elif token == '/':
            stack.append(a / b)
    else:
        try:
            stack.append(float(token))
        except ValueError:
            print("Invalid token.")
