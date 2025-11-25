from datamodels import Product
from pricing import (
    create_price,
    compute_product_price,
    generate_cart_items,
    cart_total,
    update_price,
)
from localization import localized_price_summary


def demo():
    p1 = Product("Laptop", create_price(1200.0, "USD"))
    p2 = Product("Phone", create_price(800.0, "USD"))
    p3 = Product("Tablet", create_price(500.0, "USD"))

    updated_p2 = update_price(p2, 750.0)

    computed_prices = [
        compute_product_price(p1),
        compute_product_price(updated_p2),
        compute_product_price(p3),
    ]

    cart = generate_cart_items([p1, p2, p3])
    total = cart_total(cart)

    summaries = [localized_price_summary(price) for price in computed_prices]

    return {
        "cart_total": total,
        "computed_prices": computed_prices,
        "summaries": summaries,
        "cart": cart,
    }
