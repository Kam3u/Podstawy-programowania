# Program znajduje najmniejszą i największą wartość w tablicy 2D wraz z ich pozycjami (wiersz, kolumna).
arr = [[-38, 19], [5, 40], [-7, 11], [29, 16]]

min_val = max_val = arr[0][0]
min_pos = max_pos = (0, 0)

for r in range(len(arr)):
    for c in range(len(arr[r])):
        if arr[r][c] < min_val:
            min_val = arr[r][c]
            min_pos = (r, c)
        if arr[r][c] > max_val:
            max_val = arr[r][c]
            max_pos = (r, c)

print(f"Min: {min_val} at row {min_pos[0]}, col {min_pos[1]}")
print(f"Max: {max_val} at row {max_pos[0]}, col {max_pos[1]}")
