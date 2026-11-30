import pytest

from shopcore.discount import apply_discount


def test_apply_discount():
    assert apply_discount(100, "DISCOUNT10") == pytest.approx(90)


def test_code_is_case_insensitive():
    assert apply_discount(100, "discount20") == pytest.approx(80)


def test_zero_total_stays_zero():
    assert apply_discount(0, "DISCOUNT10") == 0


def test_negative_total_is_rejected():
    with pytest.raises(ValueError):
        apply_discount(-10, "DISCOUNT10")


def test_invalid_code_is_rejected():
    with pytest.raises(ValueError):
        apply_discount(100, "GIBTSNICHT")
