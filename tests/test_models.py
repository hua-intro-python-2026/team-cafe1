import pytest
from app.models import Order
def test_order_total():
    order = Order("Toast", 2, 2.50)
    assert order.total() == 5.0

def test_order_rejects_0():
    with pytest.raises(ValueError):
        Order("Toast", quantity=0, price=2.50)

def test_order_to_dict():
    order = Order("Toast", 2, 2.50)
    assert order.to_dict() == {"item": "Toast", "quantity": 2, "price": 2.50}
