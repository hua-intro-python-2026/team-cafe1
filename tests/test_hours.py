from app.hours import is_open


def test_is_open_during_working_hours():
    assert is_open(14) is True


def test_is_open_at_opening_hour():
    assert is_open(7) is True


def test_is_closed_at_closing_hour():
    assert is_open(22) is False


def test_is_closed_early_morning():
    assert is_open(6) is False


def test_is_closed_for_invalid_hours():
    assert is_open(-1) is False
    assert is_open(24) is False