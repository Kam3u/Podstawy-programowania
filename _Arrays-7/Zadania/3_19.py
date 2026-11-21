# Program zlicza liczbę wystąpień podanej wartości w krotce.
t = (50, 20, 40, 50, 30, 50)
val = 50
print("Tuple:", ",".join(map(str, t)))
print("Value:", val)
print("Number of occurrences:", t.count(val))
