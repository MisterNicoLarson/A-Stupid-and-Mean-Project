import pytest

from calculatrice import Calculatrice


@pytest.mark.parametrize("operation", ["addition", "soustraction", "multiplication", "division", "puissance"])
@pytest.mark.parametrize("mauvaise_valeur", ["5", None, [1], True])
def test_type_invalide(calc, operation, mauvaise_valeur):
    methode = getattr(calc, operation)
    with pytest.raises(TypeError):
        methode(mauvaise_valeur, 2)
    with pytest.raises(TypeError):
        methode(2, mauvaise_valeur)


@pytest.mark.parametrize("valeur", [0, -3, 2.5, 1e308])
def test_nombres_valides(valeur):
    Calculatrice.isANumber(valeur, "a")   # ne doit rien lever


def test_message_erreur():
    with pytest.raises(TypeError, match="Number expected for a, got str"):
        Calculatrice.isANumber("x", "a")


def test_resultat_memorise(calc):
    calc.addition(2, 3)
    assert calc.resultat == 5


def test_resultat_inchange_apres_erreur(calc):
    calc.addition(2, 3)
    with pytest.raises(ZeroDivisionError):
        calc.division(1, 0)
    assert calc.resultat == 5


def test_reinitialiser(calc):
    calc.multiplication(4, 4)
    assert calc.reinitialiser() == 0
    assert calc.resultat == 0