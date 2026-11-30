import pytest

from shopcore.checkout import calculate_checkout_total
from shopcore.models import CartItem


@pytest.fixture
def sample_cart():
    return [
        CartItem(price=10, quantity=2),
        CartItem(price=5, quantity=3),
    ]


def test_checkout_with_discount(sample_cart):
    assert calculate_checkout_total(sample_cart, "SAVE10") == pytest.approx(36.40)


def test_checkout_with_unknown_code(sample_cart):
    assert calculate_checkout_total(sample_cart, "GIBTSNICHT") == pytest.approx(39.90)


def test_checkout_50_before_discount_has_shipping():
    items = [CartItem(price=50, quantity=1)]
    assert calculate_checkout_total(items, "SAVE10") == pytest.approx(49.90)


def test_checkout_60_before_discount_has_free_shipping():
    items = [CartItem(price=60, quantity=1)]
    assert calculate_checkout_total(items, "SAVE10") == pytest.approx(54)


def test_checkout_empty_cart():
    assert calculate_checkout_total([], "SAVE10") == 0


def test_checkout_rejects_invalid_item():
    items = [CartItem(price=-10, quantity=1)]
    with pytest.raises(ValueError):
        calculate_checkout_total(items, "SAVE10")


def test_checkout_rejects_negative_quantity():
    items = [CartItem(price=10, quantity=-2)]
    with pytest.raises(ValueError):
        calculate_checkout_total(items, "SAVE10")


def test_checkout_rejects_cart_with_one_invalid_item():
    items = [
        CartItem(price=10, quantity=2),
        CartItem(price=5, quantity=-1),
        CartItem(price=20, quantity=1),
    ]
    with pytest.raises(ValueError):
        calculate_checkout_total(items, "SAVE10")


def test_calculating_total_does_not_change_cart(sample_cart):
    # Arrange: die Fixture liefert den Warenkorb
    #          (10 € × 2 und 5 € × 3)

    # Act: Gesamtsumme berechnen lassen
    calculate_checkout_total(sample_cart, "SAVE10")

    # Assert: der Warenkorb ist noch genau so wie am Anfang
    assert sample_cart == [
        CartItem(price=10, quantity=2),
        CartItem(price=5, quantity=3),
    ]


def test_checkout_cart_with_zero_quantity_costs_nothing():
    items = [CartItem(price=10, quantity=0)]
    assert calculate_checkout_total(items, "SAVE10") == 0


def test_checkout_code_is_case_insensitive(sample_cart):
    assert calculate_checkout_total(sample_cart, "save10") == pytest.approx(36.40)
