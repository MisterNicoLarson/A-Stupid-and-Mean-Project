import pytest

from calculatrice import Calculatrice

@pytest.fixture
def calc():
    return Calculatrice()

@pytest.mark.parametrize("a, n, attendu", [
    (5, 2, 25),
    (2, 0, 1),
    (2, -1, 0.5),
])
def test_puissance(calc, a, n, attendu):
    assert calc.puissance(a, n) == attendu


@pytest.mark.parametrize("a, attendu", [
    (16, 4),
    (0, 0),
    (2.25, 1.5),
])
def test_racine_carree(calc, a, attendu):
    assert calc.racine_carree(a) == attendu


@pytest.mark.parametrize("a, b, exception", [
    (5, 0, ZeroDivisionError),
    (0, 0, ZeroDivisionError),
])
def test_division_erreurs(calc, a, b, exception):
    with pytest.raises(exception):
        calc.division(a, b)

@pytest.mark.parametrize("a", [-1, -4, -0.5])
def test_racine_carree_negative(calc, a):
    with pytest.raises(ValueError):
        calc.racine_carree(a)