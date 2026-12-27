class Order:
    def __init__(self, item, quantity, price):
        """ η ποσότητα πρέπει να είναι θετική"""
        if quantity <= 0:
            raise ValueError ("quantity must be positive")
        else:
            self.item = item
            self.quantity = quantity
            self.price = price

    def total(self):
        """η μέθοδος επιστρέφει ποσότητα * τιμή μονάδας"""
        return self.quantity * self.price

    def to_dict(self):
        """επιστρέφει λεξικό με item, quantity, price"""
        return {"item": self.item, "quantity": self.quantity, "price": self.price}
    
    def __repr__(self):
        """επιστρέφει κείμενο που αναπαριστά την παραγγελία"""
        return f"Order({self.item!r}, {self.quantity!r}, {self.price!r})"