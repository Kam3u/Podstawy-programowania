# Funkcja f(dice) znajduje cyfrę występującą najdłużej pod rząd w ciągu rzutów kostką.
def f(dice):
    if not dice:
        return 0
    max_streak = 1
    current_streak = 1
    best_digit = int(dice[0])
    for i in range(1, len(dice)):
        if dice[i] == dice[i - 1]:
            current_streak += 1
            if current_streak > max_streak:
                max_streak = current_streak
                best_digit = int(dice[i])
        else:
            current_streak = 1
    return best_digit

if __name__ == "__main__":
    print(f("5233165554211"))
    print(f("2133"))
