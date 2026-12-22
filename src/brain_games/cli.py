import prompt


def welcome_user() -> str:
    """
    Welcome user and get user name for play session.

    Input:
    Output:
        user_name as string

    """

    user_name = prompt.string("May I have your name? ")
    print(f"Hello, {user_name}!")
    return user_name
