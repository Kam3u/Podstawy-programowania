# Funkcja weekday(n) zwraca nazwę dnia tygodnia dla podanego numeru (1-7); program wypisuje wyniki dla dni 1, 4 i 7.
def weekday(n):
    weekdays = ["Monday", "Tuesday", "Wednesday",
                "Thursday", "Friday", "Saturday", "Sunday"]
    return weekdays[n-1]

for d in [1, 4, 7]:
    print(f"Day {d}: {weekday(d)}")
