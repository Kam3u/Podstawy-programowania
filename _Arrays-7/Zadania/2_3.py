# Program sumuje wydatki miesięczne z podziałem na kategorie, tygodnie oraz oblicza sumę całkowitą.
monthly_expenses = [
    [200, 50, 100],  # Week 1
    [180, 60, 110],  # Week 2
    [220, 55, 105],  # Week 3
    [210, 65, 95]    # Week 4
]

cat_totals = [0, 0, 0]
week_totals = []

for week in monthly_expenses:
    w_sum = 0
    for i in range(3):
        cat_totals[i] += week[i]
        w_sum += week[i]
    week_totals.append(w_sum)

print('MONTHLY EXPENSES')
print('----------------')
print('Food:', cat_totals[0])
print('Transport:', cat_totals[1])
print('Utilities:', cat_totals[2])
for i, wt in enumerate(week_totals, 1):
    print(f'Week {i}:', wt)
print('---------------')
print('TOTAL:', sum(week_totals))
