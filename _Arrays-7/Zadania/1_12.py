# Program znajduje i wypisuje kategorię o największych wydatkach miesięcznych.
categories = ["Food", "Transport", "Rent", "Entertainment"]
expenses = [500, 150, 1000, 200]

max_idx = expenses.index(max(expenses))
print("Most expensive category:", categories[max_idx])
