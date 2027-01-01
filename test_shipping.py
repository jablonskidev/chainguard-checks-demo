from decimal import Decimal

from shipping import shipping_quote


def test_small_order_pays_shipping():
    assert shipping_quote(Decimal("20")) == "Shipping: $5.00"


def test_order_of_50_ships_free():
    assert shipping_quote(Decimal("50")) == "Free shipping"
