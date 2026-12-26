from app.models import Order
from app.storage import load_records, save_records

class RecordStore:
    """Keeps track of all cafeteria orders."""

    def __init__(self):
        """Start with an empty list of orders."""
        ...

    def load(self, path):
        """Load valid orders from a CSV file and return how many were loaded."""
        ...

    def add(self, record):
        """Add a new order and return the total number of orders."""
        ...

    def by_item(self, item):
        """Find all orders for a specific item."""
        ...

    def save(self, path):
        """Write all orders back to a CSV file."""
        ...