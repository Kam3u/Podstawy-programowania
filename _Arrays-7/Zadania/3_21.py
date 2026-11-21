# Program zlicza elementy tablicy liczb rzeczywistych większe od wartości podanej z klawiatury.
arr = [1.5, 3.2, 7.8, 2.1, 9.4, 5.0]
val = float(input("Enter value: "))
count = sum(1 for x in arr if x > val)
print("Elements greater than value:", count)
