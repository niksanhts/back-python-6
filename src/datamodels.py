from dataclasses import dataclass


@dataclass
class Price:
    amount: float
    currency: str


@dataclass
class Product:
    name: str
    base_price: Price


@dataclass
class CartItem:
    product: Product
    quantity: int
