import pytest
from app.models import Order
from app.store import RecordStore


def test_by_item_when_store_is_empty(): #we create a test when the store is empty and we search for an item
    store = RecordStore() #store takes data from RecordStore class
    assert store.by_item("Coffee") == [] #we expect an empty list when we search for "Coffee" in an empty store


def test_add_multiple_same_items(): #we create a test when we add multiple orders of the same item and check if they are stored correctly
    store = RecordStore() #store takes data from RecordStore class
    store.add(Order("Espresso", 1, 1.80)) #we add an order for "Espresso" with quantity 1 and price 1.80
    store.add(Order("Espresso", 2, 1.80)) #we add another order for "Espresso" with quantity 2 and price 1.80
    assert len(store.by_item("Espresso")) == 2 #we expect the length of the list returned by by_item("Espresso") to be 2 since we added two orders for "Espresso"


def test_load_missing_file_returns_zero(tmp_path): #we create a test to check if loading a missing file returns zero
    store = RecordStore() #store takes data from RecordStore class
    assert store.load(tmp_path / "does_not_exist.csv") == 0 #we expect the load method to return 0 when trying to load a missing file


def test_negative_value(): #we create a test to check if creating an order with negative quantity raises a ValueError
    with pytest.raises(ValueError): #we expect a ValueError to be raised when we try to create an order with negative quantity
        Order("Espresso", -3, 1.80) #we try to create an order for "Espresso" with negative quantity -3 and price 1.80, which should raise a ValueError

#note: with pytest.raises(ValueError) passes only if the code inside raises a ValueError