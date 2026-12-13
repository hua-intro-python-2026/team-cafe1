def revenue(orders):
    total = 0
    for order in orders:
        total = total + order["quantity"] * order["price"]
    return round(total, 2)
