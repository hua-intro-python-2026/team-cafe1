from app.models import Order
from app.storage import load_records, save_records

class RecordStore:
    """Keeps track of all cafeteria orders."""

    def __init__(self):
        """Start with an empty list of orders."""
        self.records = [] #we create an empty list to store the orders

    def load(self, path):
        """Load valid orders from a CSV file and return how many were loaded."""
        try:
            raw_records = load_records(path)  #we try to load records from the CSV file
        except FileNotFoundError:  #if the file does not exist
            self.records = []  #we keep the list empty
            return 0  #we return 0 loaded orders
        self.records = []  #we use an empty list to store the orders
        for row in raw_records:  #we loop through each row in raw_records
            order = Order(row["item"], int(row["quantity"]), float(row["price"]))  #we convert row to an οrder object
            self.records.append(order)  # we add the order to the records list
        return len(self.records)  #we return how many orders were loaded

    def add(self, record):
        """Add a new order and return the total number of orders."""
        self.records.append(record) #we add the new order to the records list
        return len(self.records) #we return the length of the records list, which represents the total number of orders

    def by_item(self, item):
        """Find all orders for a specific item."""
        result = [] #we create an empty list to store the orders for the specific item
        for r in self.records: #for each order in the records list
            if r.item == item: #if the item of the order matches 
                result.append(r) #we add the order to the result list
        return result #we return the result list 
 
    def save(self, path):
        """Write all orders back to a CSV file."""
        dicts = [] #we create an empty list to store the orders as dictionaries
        for r in self.records: #for each order in the records list
            dicts.append(r.to_dict()) #we convert the order to a dictionary using the to_dict method and add it to the dicts list
        save_records(path, dicts) #we save the orders as dictionaries to the CSV file using the save_records function