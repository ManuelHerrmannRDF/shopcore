import pytest

from shopcore.models import CartItem
from shopcore.pricing import calculate_total


def test_calculate_total():
    items = [CartItem(price=10, quantity=2), CartItem(price=5, quantity=3)]
    result = calculate_total(items)

    assert result == 35


def test_empty_cart():
    assert calculate_total([]) == 0


def test_negative_quantity_is_rejected():
    items = [CartItem(price=10, quantity=-2)]

    with pytest.raises(ValueError):
        calculate_total(items)


def test_negative_price_is_rejected():
    items = [CartItem(price=-10, quantity=2), CartItem(price=-5, quantity=3)]

    with pytest.raises(ValueError):
        calculate_total(items)


@pytest.mark.parametrize(
    "price, quantity, expected",
    [
        (10, 2, 20),
        (5, 3, 15),
        (0, 10, 0),
        (2.5, 4, 10),
    ],
)
def test_item_subtotal(price, quantity, expected):
    assert calculate_total([CartItem(price=price, quantity=quantity)]) == expected


@pytest.mark.parametrize(
    "items, expected",
    [
        ([CartItem(price=10, quantity=2), CartItem(price=5, quantity=3)], 35),
        ([CartItem(price=0, quantity=10), CartItem(price=2.5, quantity=4)], 10),
        (
            [
                CartItem(price=1, quantity=1),
                CartItem(price=1, quantity=1),
                CartItem(price=1, quantity=1),
            ],
            3,
        ),
    ],
)
def test_valid_carts(items, expected):
    assert calculate_total(items) == expected
