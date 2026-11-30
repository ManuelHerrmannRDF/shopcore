import pytest

from shopcore.discount import apply_discount


def test_apply_discount():
    assert apply_discount(100, "SAVE10") == pytest.approx(90)


def test_code_is_case_insensitive():
    assert apply_discount(100, "save10") == pytest.approx(90)


def test_zero_total_stays_zero():
    assert apply_discount(0, "SAVE10") == 0


def test_negative_total_is_rejected():
    with pytest.raises(ValueError):
        apply_discount(-10, "SAVE10")


def test_unknown_code_leaves_total_unchanged():
    assert apply_discount(100, "FALSCHER CODE") == 100


@pytest.mark.parametrize("code", [" SAVE10", "SAVE10 ", "  save10  "])
def test_whitespace_around_code_is_ignored(code):
    assert apply_discount(100, code) == pytest.approx(90)
