from app.stats import revenue
from app.records import SAMPLE

def test_revenue_for_two_Toasts():

    assert revenue([SAMPLE[0]]) == 5.00

def test_revenue_for_one_coffee():

    assert revenue([SAMPLE[1]]) == 2.80

def test_revenue_for_one_Toast():

    assert revenue([SAMPLE[2]]) == 2.50

def test_revenue_for_all():

    assert revenue(SAMPLE) == 10.30

def test_revenue_for_none():

    assert revenue([]) == 0.00