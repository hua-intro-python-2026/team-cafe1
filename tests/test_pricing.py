from app.pricing import line_total


def test_line_total_for_three_items():
    assert line_total(2.50, 3) == 7.5

def test_line_total_for_two_items():
    assert line_total(2.50, 2) == 5.0

def test_line_total_for_one_items():
    assert line_total(2.50, 1) == 2.50

def test_line_total_for_zero_items():
    assert line_total(2.50, 0) == 0