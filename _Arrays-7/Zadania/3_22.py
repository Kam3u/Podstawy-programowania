# Program oddziela liczby parzyste od nieparzystych, umieszczając parzyste na początku tablicy.
arr = [7, 9, 2, 4, 5, 6]
evens = [x for x in arr if x % 2 == 0]
odds = [x for x in arr if x % 2 != 0]
arr = evens + odds
print("arr =", arr)
