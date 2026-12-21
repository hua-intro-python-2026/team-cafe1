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
def save_records(records, path): #we create the funtion save_records with 2 variables
    lines = ["item,quantity,price"]  #we start a list with the header
    for r in records: #for every record in the list of records
        row = f"{r['item']},{r['quantity']},{r['price']}" #we create a string with the values of the record
        lines.append(row)  #we add each row to the list
    with open(path, "w", encoding="utf-8") as f: #we open the file in write mode (utf-8) and auto-close it
        f.write("\n".join(lines) + "\n")  #we join all lines and write them
    return len(records)  #we return the number of records written
