# Zadanie 9/3.1: Operacje na stosie (LIFO) z użyciem listy: push (append) oraz pop (pop()).
# Ostatni dodany element jest zdejmowany jako pierwszy; pętla while opróżnia stos i sumuje resztę.
stack = []

for num in [2, 3, 7, 4, 1, 9, 8]:
    stack.append(num)

last_two_sum = stack.pop() + stack.pop()
print("Sum of last two numbers:", last_two_sum)

remaining_sum = 0
while len(stack) > 0:
    remaining_sum += stack.pop()

print("Sum of remaining stack elements:", remaining_sum)
