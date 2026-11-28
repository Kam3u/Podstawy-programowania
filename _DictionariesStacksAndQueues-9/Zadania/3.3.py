# Zadanie 9/3.3: Sprawdzanie poprawności nawiasów (), {}, [] w wyrażeniu za pomocą stosu.
# Otwierające nawiasy odkładamy na stos, a przy zamykającym sprawdzamy, czy na szczycie stosu jest jego para.
expression1 = "[(2+3)*4+5]/6-{(7*8)+[4]}"
expression2 = "[(2+3]/4)"
expression3 = "(2-3*4+(5/6)"

opening = "({["
closing = ")}]"
pairs = {')': '(', '}': '{', ']': '['}


def brackets_ok(expression):
    stack = []
    for char in expression:
        if char in opening:
            stack.append(char)
        elif char in closing:
            if not stack or stack[-1] != pairs[char]:
                return False
            stack.pop()
    return len(stack) == 0


for idx, expr in enumerate([expression1, expression2, expression3], start=1):
    if brackets_ok(expr):
        print(f"Expression {idx}: brackets ok")
    else:
        print(f"Expression {idx}: brackets not correct")
