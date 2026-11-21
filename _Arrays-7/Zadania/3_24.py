# Funkcja rand_elem(array) losuje element z tablicy; program wypisuje kilka losowo wybranych wartości.
import random

def rand_elem(array):
    return random.choice(array)

arr = [10, 20, 30, 40, 50]
for _ in range(3):
    print(rand_elem(arr))
