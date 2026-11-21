# Program importuje moduł MyArrays i wypisuje statystyki dla podanego ciągu liczb.
import MyArrays

nums = [7, 3, 8, 5, 2]
print("Numbers:", ",".join(map(str, nums)))
print("Second largest number:", MyArrays.second_largest(nums))
print("Median:", MyArrays.median(nums))
mm = MyArrays.min_max(nums)
print(f"Smallest and largest number: {mm[0]},{mm[1]}")
print("Numbers as a string:", MyArrays.as_string(nums))
