import pytest

from shopcore.shipping import calculate_shipping_costs


def test_shipping_is_free_for_empty_cart():
    assert calculate_shipping_costs(0) == 0


def test_shipping_costs_for_small_order():
    assert calculate_shipping_costs(25) == pytest.approx(4.90)


def test_shipping_costs_just_below_50():
    assert calculate_shipping_costs(49.99) == pytest.approx(4.90)


def test_shipping_is_free_at_50():
    assert calculate_shipping_costs(50) == 0


def test_shipping_is_free_above_50():
    assert calculate_shipping_costs(100) == 0


def test_negative_total_is_rejected():
    with pytest.raises(ValueError):
        calculate_shipping_costs(-10)
