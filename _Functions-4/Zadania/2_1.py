# Program demonstruje użycie wbudowanych funkcji Pythona (max, min, len, input, int, bin, hex, ord, abs).
max_number = max(7, 5, 6, 3, 8, 2)
print('Max number of 7,5,6,3,8,2 is', max_number)

min_number = min(4, 7, 2, 3, 9, 8)
print('Min number of 4,7,2,3,9,8 is', min_number)

str_length = len("computer science")
print('The number of characters in "computer science" is', str_length)

letter = input('Enter a letter: ')
print('Letter read from keyboard:', letter)

num_from_str = int("20303")
print('Number representing string "20303":', num_from_str)

bin_str = bin(304)
print('Binary string representing 304:', bin_str)

hex_str = hex(304)
print('Hexadecimal string representing 304:', hex_str)

euro_unicode = ord('€')
print('Unicode code of €:', euro_unicode)

abs_val = abs(-17)
print('Absolute value of -17:', abs_val)
