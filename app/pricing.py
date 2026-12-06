# Kόστος μιας γραμμής παραγγελίας στην καφετέρια.
# Aν ένας καφές κοστίζει 2.5€ και ο πελάτης παίρνει 3, τότε έχουμε σύνολο 7.5
# Ο φοιτητής έχει 20% έκπτωση, θα πάρει τον ένα καφέ 2€

def order_total(price, quantity, is_student):
    """Return the total with a 20% student discount."""
    if price < 0 or quantity < 0:
        raise ValueError("price, and quantity non_negative")
    if is_student:
        price = price * 0.80
    return round(price * quantity, 2)