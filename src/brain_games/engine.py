from random import randint

import prompt

from brain_games.cli import welcome_user
from brain_games.scripts.brain_even import RULE, is_even

# ---------------------------------------------------------


def show_game_outro(user_name: str, is_win: bool, win_count: int):
    print("Game over!")
    if is_win:
        print(f"wow, you won {win_count} games, {user_name}!")
    elif not is_win:
        print(f"You lost, {user_name} :(\nYour win count: {win_count}")
    print("Thank you for playing!")

    return


# ---------------------------------------------------------


def run_game_loop():
    """
    Main game loop with session stats
    """
    game_stats = {
        "is_victory": False,
        "win_count": 0,
        "user_name": "",
        "current_game": "even",
        "game_over": False,
    }

    print("Hello from brain-games!")
    game_stats["user_name"] = welcome_user()
    print(RULE)

    for _ in range(1, 4):
        this_round_num = randint(1, 10000)
        this_round_num_even = is_even(this_round_num)
        print(f"Question {this_round_num}")

        if this_round_num_even == (
            True if prompt.string("Your answer: ") == "yes" else False
        ):
            game_stats["win_count"] += 1
        else:
            game_stats["game_over"] = True
            break

        game_stats["is_victory"] = game_stats["win_count"] == 3 

    if game_stats["game_over"] == True or game_stats["win_count"] == 3:
        show_game_outro(
            game_stats["user_name"],
            game_stats["is_victory"],
            game_stats["win_count"],
        )

# ---------------------------------------------------------