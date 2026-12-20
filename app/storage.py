"""Load and save the team's records in data/records.csv."""
import csv

def load_records(path):
    """Return the records in the CSV file at path; skip rows whose numbers cannot be converted."""

    entries = []
    with open(path, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            try:
               row["quantity"] = int(row["quantity"])
               row["price"]= float(row["price"])
            except ValueError:
                continue
            entries.append(row)
    return entries