from datetime import date
from decimal import Decimal

from shipping import shipping_quote

ORDER_DATE = date(2027, 1, 3)


def test_small_order_pays_shipping():
    quote = shipping_quote(Decimal("20"), ORDER_DATE)
    assert quote == "Shipping: $5.00. Arrives by Jan 8"


def test_order_of_50_ships_free():
    quote = shipping_quote(Decimal("50"), ORDER_DATE)
    assert quote == "Free shipping. Arrives by Jan 8"
