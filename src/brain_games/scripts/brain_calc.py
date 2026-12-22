from random import choice, randint

import prompt

RULE_CALC = "What is the result of the expression?"


def play_calc(
    game_stats=None,
):
    if game_stats is None:
        game_stats = {
            "is_victory": False,
            "win_count": 0,
            "user_name": "",
            "current_game": "even",
            "game_over": False,
            "rounds_to_win": 3,
        }
    a, b = randint(1, 100), randint(1, 100)
    sign = choice(["+", "-", "*"])
    print(f"Question: {a}{sign}{b}")

    if sign == "+":
        result = str(a + b)

    elif sign == "-":
        result = str(a - b)

    elif sign == "*":
        result = str(a * b)

    if result == prompt.string("Your answer: "):
        new_win_count = game_stats["win_count"] + 1
        return {
            **game_stats,
            "win_count": new_win_count,
            "is_victory": new_win_count == game_stats["rounds_to_win"],
        }
    else:
        return {
            **game_stats,
            "game_over": True,
        }


# ---------------------------------------------


if __name__ == "__main__":
    play_calc()
