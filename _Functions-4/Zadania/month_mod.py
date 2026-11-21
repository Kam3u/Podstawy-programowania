# Moduł zawierający funkcję month(n) zwracającą nazwę miesiąca dla numeru od 1 do 12.
def month(n):
    months = ["January", "February", "March", "April", "May", "June",
              "July", "August", "September", "October", "November", "December"]
    return months[n - 1]
