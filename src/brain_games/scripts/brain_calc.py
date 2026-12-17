import random
from random import randint

import prompt

RULE_CAIC = 'What is the result of the expression?'


def play_calc(is_victory=False, win_count=0, rounds=3):
    for _ in range(rounds):
        a, b = randint(1, 100), randint(1, 100)
        sign = random.choice("+", "-", "*")
        print(f"Question: {a}{sign}{b}")

        if sign == "+":
            result = a + b

        elif sign == "-":
            result = a - b

        elif sign == "*":
            result = a * b

        if result == prompt.string("Your answer: "):
            win_count += 1
        else:
            break

    is_victory = win_count == 3 
    return is_victory, win_count, 

# ---------------------------------------------


if __name__ == "__main__":
    play_calc()