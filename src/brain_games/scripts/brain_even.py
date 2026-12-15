from random import randint

import prompt

RULE = 'Answer "yes" if the number is even, otherwise answer "no".'


def is_even(num_to_check):
    '''
    '''
    even_flag = False
    
    if num_to_check % 2 == 0:
        even_flag = True
    
    return even_flag

# ---------------------------------------------


def play_even(is_victory = False, win_count = 0, rounds = 3):
    for _ in range(rounds):
        this_round_num = randint(1, 10000)
        this_round_num_even = is_even(this_round_num)
        print(f"Question {this_round_num}")

        if this_round_num_even == (
            True if prompt.string("Your answer: ") == "yes" else False
        ):
            win_count += 1
        else:
            break

    is_victory = win_count == 3 
    return is_victory, win_count, 

# ---------------------------------------------


if __name__ == "__main__":
    play_even()