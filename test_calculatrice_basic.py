import pytest

from calculatrice import Calculatrice

@pytest.fixture
def calc():
    return Calculatrice()

def test_add_error(calc):
    assert calc.addition(5,2) == 13 # Error

def test_add_work(calc):
    assert calc.addition(7,7) == 14 # Work

def test_soustraction_error(calc):
    assert calc.soustraction(5,-2) == 13 # Error

def test_soustraction_work(calc):
    assert calc.soustraction(5,2) == 3 # Work

def test_multi_eror(calc):
    assert calc.multiplication(2,-5) == 10 # Error

def test_multi_work(calc):
    assert calc.multiplication(-2,-5) == 10 # Work

def test_div_error(calc):
    assert calc.division(5,2) == 5 # Error

def test_division_par_zero(calc):
    with pytest.raises(ZeroDivisionError):
        calc.division(5, 0)

def test_div_work(calc):
    assert calc.division(5,1) == 5 # Work