import random, prompt
from random import randint 

RULE_CALC = 'What is the result of the expression?'


def play_calc(game_stats):
    a, b = randint(1, 100), randint(1, 100)
    sign = random.choice(["+", "-", "*"])
    print(f"Question: {a}{sign}{b}")

    if sign == "+":
        result = str(a + b)

    elif sign == "-":
        result = str(a - b)

    elif sign == "*":
        result = str(a * b)

        if result == prompt.string("Your answer: "):
            win_count += 1
        else:
            break

    is_victory = win_count == 3 
    return is_victory, win_count, 

# ---------------------------------------------


if __name__ == "__main__":
    play_calc()