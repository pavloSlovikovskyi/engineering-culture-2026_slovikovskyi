import pytest

from legacy.pricing import calculate_order_total


def order(price, quantity=1, customer="guest", promo=None, region="local"):
    return calculate_order_total([{"price": price, "quantity": quantity}], customer, promo, region)


def test_empty_local_order():
    assert calculate_order_total([], "guest", None, "local") == 0


@pytest.mark.parametrize("price,quantity", [(-5, 1), (10, 0), (10, -1)])
def test_invalid_line_is_ignored(price, quantity):
    items = [{"price": 20, "quantity": 1}, {"price": price, "quantity": quantity}]
    assert calculate_order_total(items, "guest", None, "local") == 20


@pytest.mark.parametrize("quantity,expected", [(1, 10), (9, 90), (10, 95)])
def test_bulk_discount_boundary(quantity, expected):
    assert order(10, quantity) == expected


@pytest.mark.parametrize(
    "customer,price,expected",
    [
        ("regular", 500, 500),
        ("regular", 501, 475.95),
        ("regular", 1000, 950),
        ("regular", 1001, 900.90),
        ("vip", 600, 540),
        ("vip", 1200, 1020),
        ("staff", 600, 510),
        ("staff", 1200, 960),
        ("guest", 1200, 1200),
    ],
)
def test_customer_discount(customer, price, expected):
    assert order(price, customer=customer) == expected


@pytest.mark.parametrize(
    "promo,price,expected",
    [
        ("SPRING", 300, 300),
        ("SPRING", 301, 251),
        ("WELCOME", 200, 190),
        ("UNKNOWN", 400, 400),
    ],
)
def test_promo_code(promo, price, expected):
    assert order(price, promo=promo) == expected


@pytest.mark.parametrize(
    "region,price,expected",
    [
        ("national", 800, 860),
        ("national", 801, 801),
        ("international", 800, 950),
        ("international", 801, 901),
        ("unknown", 100, 250),
    ],
)
def test_delivery_threshold(region, price, expected):
    assert order(price, region=region) == expected


def test_delivery_uses_discounted_total():
    assert order(840, promo="WELCOME", region="national") == 858


def test_rounding_after_discount():
    assert order(10.13, promo="WELCOME") == 9.62
