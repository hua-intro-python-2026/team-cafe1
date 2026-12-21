from app.storage import load_records

def test_load_valid_record(tmp_path):
  data = tmp_path / "records.csv"
  data.write_text("item,quantity,price\nToast,2,2.50\n", encoding="utf-8")
  assert load_records(data) ==  [{"item": "Toast", "quantity": 2, "price": 2.5}]

def test_load_header(tmp_path):
  data = tmp_path / "records.csv"
  data.write_text("item,quantity,price\n", encoding="utf-8")
  assert load_records(data) ==  []

def test_load_bad_row(tmp_path):
  data = tmp_path / "records.csv"
  data.write_text("item,quantity,price\nToast,2,2.50\nCoffee,ten,2.80", encoding="utf-8")
  assert load_records(data) ==  [{"item": "Toast", "quantity": 2, "price": 2.5}]
