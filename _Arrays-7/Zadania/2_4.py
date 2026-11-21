# Funkcja weekday(n) zwraca nazwę dnia, a day_meal_plan(...) łączy posiłki dnia; program wypisuje tygodniowy jadłospis.
meal_plan = [
    ["Oatmeal", "Grilled Chicken Salad", "Spaghetti"],
    ["Pancakes", "Sandwich", "Steak"],
    ["Smoothie", "Chicken Wrap", "Salmon"],
    ["Eggs", "Pasta", "Soup"],
    ["Toast", "Burrito", "Pizza"],
    ["Cereal", "Salad", "Fish Tacos"],
    ["Bagel", "Rice and Beans", "Stir-fry"]
]

def weekday(n):
    weekdays = ["Monday", "Tuesday", "Wednesday",
                "Thursday", "Friday", "Saturday", "Sunday"]
    return weekdays[n-1]

def day_meal_plan(meal_plan, day_number):
    return ", ".join(meal_plan[day_number-1])

print("WEEKLY MEAL PLAN")
print("(Breakfast, Lunch, Dinner)")
print("==========================")
for d in range(1, 8):
    print(f"{weekday(d)}: {day_meal_plan(meal_plan, d)}")
