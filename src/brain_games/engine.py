import prompt

from brain_games.cli import welcome_user
from brain_games.scripts.brain_even import RULE_EVEN, play_even
from brain_games.scripts.brain_calc import RULE_CALC, play_calc

SUBGAMES = {
    'calc': {
        'call': play_calc, 
        'rule':RULE_CALC},
    'even': {
        'call': play_even, 
        'rule':RULE_EVEN},
}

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

def call_subgame(game_stats: dict, choosen_subgame: str) -> dict:
    subgame_fn = SUBGAMES[choosen_subgame]["call"]
    return subgame_fn(game_stats)


# ---------------------------------------------------------


def run_game_loop(rounds = 3):
    """
    Main game loop with session stats
    """
    game_stats = {
        "is_victory": False,
        "win_count": 0,
        "user_name": "",
        "current_game": "even",
        "game_over": False,
        "rounds_to_win": 3,
    }

    print("Hello from brain-games!")
    game_stats["user_name"] = welcome_user()

    chosen_subgame = prompt.string(f'Choose your game: type "even" or "calc"')
    
    while not game_stats["game_over"] and not game_stats["is_victory"]:
        print(SUBGAMES[chosen_subgame]["rule"])
        for _ in range(rounds):
            game_stats = call_subgame(game_stats, chosen_subgame)

            if game_stats["game_over"]: 
                break 
            
            game_stats = {
            **game_stats,
            "is_victory": game_stats["win_count"] == game_stats["rounds_to_win"],
            }

    show_game_outro(
        game_stats["user_name"],
        game_stats["is_victory"],
        game_stats["win_count"],
        )

# ---------------------------------------------------------


if __name__ == "__main__":
    run_game_loop()