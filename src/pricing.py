from decimal import Decimal
from datamodels import Price, Product, CartItem
from number_tools import apply_discount, round_decimal, decimal_add
from random_tools import random_quantity


def create_price(amount, currency):
    d = round_decimal(amount)
    return Price(float(d), currency)


def compute_product_price(product: Product):
    discounted = apply_discount(product.base_price.amount)
    return Price(float(round_decimal(discounted)), product.base_price.currency)


def generate_cart_items(products):
    result = []
    for p in products:
        q = random_quantity()
        result.append(CartItem(product=p, quantity=q))
    return result


def cart_total(cart_items):
    total = Decimal("0")
    for item in cart_items:
        subtotal = Decimal(str(item.product.base_price.amount)) * item.quantity
        total = decimal_add(total, subtotal)
    return float(round_decimal(total))


def update_price(product: Product, new_amount):
    product.base_price.amount = float(round_decimal(new_amount))
    return product
