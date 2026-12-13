#Filter functions for cafeteria orders.

def orders_of(orders, item):
    """Return a new list with the orders for item, in the same order. [] if none."""
    return [order for order in orders if order["item"] == item]