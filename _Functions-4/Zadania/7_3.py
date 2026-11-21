# Program wczytuje numer miesiąca i wypisuje jego nazwę z wykorzystaniem modułu month_mod.
import month_mod

n = int(input("Enter month number: "))
print(f"The name of month {n} is {month_mod.month(n)}")
