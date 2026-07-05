import random


def generate_secret(min_value=1, max_value=20):
    return random.randint(min_value, max_value)


def check_guess(guess, secret):
    if guess < secret:
        return 'Too low'
    if guess > secret:
        return 'Too high'
    return 'Correct'
