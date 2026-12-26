class Order:
    def __init__(self, item, quantity, price):
        """ η ποσότητα πρέπει να είναι θετική"""
        ...

    def total(self):
        """η μέθοδος επιστρέφει ποσότητα * τιμή μονάδας"""
        ...

    def to_dict(self):
        """επιστρέφει λεξικό με item, quantity, price"""
        ...

    def __repr__(self):
        """επιστρέφει κείμενο που αναπαριστά την παραγγελία"""
        ...