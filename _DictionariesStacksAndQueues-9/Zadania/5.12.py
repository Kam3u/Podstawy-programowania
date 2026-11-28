# Zadanie 9/5.12: Odwracanie dowolnego tekstu wprowadzonego z klawiatury z użyciem stosu.
# Wkładamy znaki na stos (append), a następnie zdejmujemy je (pop), tworząc napis w odwrotnej kolejności.
def reverse_string(text):
    stack = []
    for char in text:
        stack.append(char)

    reversed_text = ""
    while len(stack) > 0:
        reversed_text += stack.pop()

    return reversed_text


user_text = input("Enter text to reverse: ")
print("Reversed text:", reverse_string(user_text))
