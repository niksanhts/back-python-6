import random


def choose_random_discount():
    return random.choice([0.05, 0.1, 0.15])


def random_quantity(min_q=1, max_q=5):
    return random.randint(min_q, max_q)


def random_currency():
    return random.choice(["USD", "EUR", "JPY"])
