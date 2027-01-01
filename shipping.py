from decimal import Decimal

from babel.numbers import format_currency

SHIPPING_FEE = Decimal("5.00")
FREE_SHIPPING_FROM = Decimal("50.00")


def shipping_quote(subtotal):
    if subtotal >= FREE_SHIPPING_FROM:
        return "Free shipping"
    fee = format_currency(SHIPPING_FEE, "USD", locale="en_US")
    return f"Shipping: {fee}"
