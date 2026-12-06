import pytest
from app.pricing import order_total


def test_order_total_for_three_items():
    assert order_total(2.50, 3, False) == 7.5

def test_order_total_for_two_items():
    assert order_total(2.50, 2, False) == 5.0

def test_order_total_for_one_items():
    assert order_total(2.50, 1, False) == 2.50

def test_order_total_for_zero_items():
    assert order_total(2.50, 0, False) == 0


def test_order_total_with_student_discount():
    assert order_total(2.50, 3, True) == 6.00

def test_order_total_rejects_negative_price():
    with pytest.raises(ValueError):
        order_total(-2.50, 1, False)

def test_order_total_rejects_negative_quantity():
    with pytest.raises(ValueError):
        order_total(2.50, -1, False)