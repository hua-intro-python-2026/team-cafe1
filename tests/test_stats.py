from app.stats import revenue
from app.records import SAMPLE

def test_revenue_for_two_Toats():

    assert revenue([SAMPLE[0]]) == 5.00

def test_revenue_for_one_coffe():

    assert revenue([SAMPLE[1]]) == 2.80

def test_revenue_for_one_Toats():

    assert revenue([SAMPLE[2]]) == 2.50

def test_revenue_for_all():

    assert revenue(SAMPLE) == 10.30

def test_revenue_for_none():

    assert revenue([]) == 0.00