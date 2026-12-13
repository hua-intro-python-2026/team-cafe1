from app.filters import orders_of
from app.records import SAMPLE

def test_orders_of_coffee():
    result = orders_of(SAMPLE, "Coffee")
    assert result == [{"item": "Coffee", "quantity": 1, "price": 2.80}]

def test_orders_of_toast_with_small_t():
    assert orders_of(SAMPLE, "toast") == []

def test_orders_of_missing_item():
    assert orders_of(SAMPLE, "Juice") == []
    