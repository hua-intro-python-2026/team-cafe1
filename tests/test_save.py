from app.storage import save_records


def test_save_valid_records(tmp_path):
    data = tmp_path / "records.csv"  #we make a temporary csv file
    records = [  #we make a list of dictionaries
        {"item": "Toast", "quantity": 2, "price": 2.5},
        {"item": "Coffee", "quantity": 1, "price": 2.8},
    ]
    written = save_records(records, data)  #we run the function and save the result
    assert written == 2  #we check that it returns 2
    content = data.read_text(encoding="utf-8")  #we read the text inside the file
    assert content == "item,quantity,price\nToast,2,2.5\nCoffee,1,2.8\n"  #we check that the text is correct


def test_save_empty_records(tmp_path):  #we test with an empty list
    data = tmp_path / "records.csv"
    written = save_records([], data)
    assert written == 0  #we check that it returns 0
    content = data.read_text(encoding="utf-8")
    assert content == "item,quantity,price\n"  #we check that it only has the header


def test_save_single_record(tmp_path):  #we test with one record
    data = tmp_path / "records.csv"
    records = [{"item": "Juice", "quantity": 3, "price": 2.0}]
    written = save_records(records, data)
    assert written == 1  #we check that it returns 1
    content = data.read_text(encoding="utf-8")
    assert content == "item,quantity,price\nJuice,3,2.0\n"