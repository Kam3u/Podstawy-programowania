# Program zamienia miejscami pierwszą i ostatnią kolumnę tablicy 3x5 oraz wypisuje macierz przed i po zmianie.
arr = [
    [1, 2, 3, 4, 5],
    [6, 7, 8, 9, 10],
    [11, 12, 13, 14, 15]
]

print("Before:")
for row in arr:
    print(*row)

for row in arr:
    row[0], row[-1] = row[-1], row[0]

print("\nAfter:")
for row in arr:
    print(*row)
