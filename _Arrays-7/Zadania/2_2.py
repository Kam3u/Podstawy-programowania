# Program wypisuje planszę do gry w kółko i krzyżyk (tablicę 2D 3x3) w wierszach i kolumnach.
tic_tac_toe_board = [
    ['X', 'O', 'X'],
    [' ', 'X', 'O'],
    ['O', ' ', 'X']
]

for row in tic_tac_toe_board:
    for item in row:
        print(item, end=" ")
    print()
