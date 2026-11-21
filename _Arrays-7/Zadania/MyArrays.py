# Moduł z funkcjami operującymi na tablicach: _sort_copy, second_largest, min_max_diff, median, min_max, as_string.
def _sort_copy(arr):
    a = arr.copy()
    for i in range(len(a)):
        for j in range(len(a) - i - 1):
            if a[j] > a[j+1]:
                a[j], a[j+1] = a[j+1], a[j]
    return a

def second_largest(arr):
    s = _sort_copy(arr)
    return s[-2]

def min_max_diff(arr):
    s = _sort_copy(arr)
    return s[-1] - s[0]

def median(arr):
    s = _sort_copy(arr)
    n = len(s)
    if n % 2 == 1:
        return s[n // 2]
    return (s[n // 2 - 1] + s[n // 2]) / 2

def min_max(arr):
    s = _sort_copy(arr)
    return [s[0], s[-1]]

def as_string(arr):
    res = ""
    for i in range(len(arr)):
        res += str(arr[i])
        if i < len(arr) - 1:
            res += "-"
    return res
