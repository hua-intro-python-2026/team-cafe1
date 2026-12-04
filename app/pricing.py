# Kόστος μιας γραμμής παραγγελίας στην καφετέρια.
# Aν ένας καφές κοστίζει 2.5€ και ο πελάτης παίρνει 3, τότε έχουμε σύνολο 7.5

def line_total(unit_price, quantity):
    return round(unit_price * quantity, 2)