# Program sprawdza, czy podana liczba mieści się w przedziale <2, 15>, używając modułu range_mod.
import range_mod

num = int(input("A number: "))
res = "yes" if range_mod.in_range(num, 2, 15) else "no"
print(f"Number {num} in the range <2,15>: {res}")
