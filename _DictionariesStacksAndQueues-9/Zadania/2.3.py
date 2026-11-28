# Zadanie 9/2.3: Wyznaczanie nieobecnych studentów za pomocą różnicy zbiorów (operator '-').
# all_students - attended_students zwraca osoby obecne w pierwszym zbiorze, a nieobecne w drugim.
all_students = {"Alice", "John", "Sara", "Bob"}
attended_students = {"Alice", "Bob"}

absent_students = all_students - attended_students
print(absent_students)
