# Funkcja occurs(number, array) sprawdza obecność liczby w tablicy; program pobiera liczbę od użytkownika.
def occurs(number, array):
    return number in array

arr = [15, 38, 7, 23, 14]
num = int(input("Number: "))
print("Array:", *arr)
if occurs(num, arr):
    print(f"Result: number {num} appears in the array")
else:
    print(f"Result: number {num} does not appear in the array")
