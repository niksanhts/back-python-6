from decimal import Decimal, ROUND_HALF_UP
import math
from random_tools import choose_random_discount


def round_decimal(value):
    return Decimal(value).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def apply_discount(amount):
    d = choose_random_discount()
    return amount * (1 - d)


def price_with_tax(amount):
    return amount * math.exp(0.05)


def normalize_price(amount):
    return math.fsum([amount])


def sqrt_price(amount):
    return math.sqrt(amount)


def decimal_add(a, b):
    return Decimal(a) + Decimal(b)
