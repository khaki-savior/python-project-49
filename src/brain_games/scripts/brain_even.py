from random import randint

import prompt

RULE_EVEN = 'Answer "yes" if the number is even, otherwise answer "no".'


def is_even(num_to_check):
    """ """
    even_flag = False

    if num_to_check % 2 == 0:
        even_flag = True

    return even_flag


# ---------------------------------------------


def play_even(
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
    this_round_num = randint(1, 10000)
    result = is_even(this_round_num)
    print(f"Question {this_round_num}")

    if result == (True if prompt.string("Your answer: ") == "yes" else False):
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
    play_even()
