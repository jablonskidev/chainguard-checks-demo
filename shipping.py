from datetime import timedelta
from decimal import Decimal

from babel.dates import format_date
from babel.numbers import format_currency

SHIPPING_FEE = Decimal("5.00")
FREE_SHIPPING_FROM = Decimal("50.00")
DELIVERY_DAYS = 5


def shipping_quote(subtotal, order_date):
    if subtotal >= FREE_SHIPPING_FROM:
        price = "Free shipping"
    else:
        fee = format_currency(SHIPPING_FEE, "USD", locale="en_US")
        price = f"Shipping: {fee}"
    arrives = format_date(order_date + timedelta(days=DELIVERY_DAYS), "MMM d", locale="en_US")
    return f"{price}. Arrives by {arrives}"
