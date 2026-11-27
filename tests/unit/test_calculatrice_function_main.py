import pytest
from calculatrice import main

def lancer_main(monkeypatch, capsys, saisies):
    reponses = iter(saisies + ["q"])
    monkeypatch.setattr("builtins.input", lambda _: next(reponses))
    main()
    return capsys.readouterr().out

@pytest.mark.parametrize("saisie, attendu", [
    ("3 + 4", "= 7.0"),
    ("10 / 4", "= 2.5"),
    ("sqrt 16", "= 4.0"),
    ("reset", "= 0"),
    ("5 / 0", "Erreur"),
    ("sqrt -4", "Erreur"),
    ("abc + 1", "Erreur"),
    ("3 ^ 4", "Unknown operator"),
    ("3 +", "Invalid format"),
    ("sqrt", "Invalid format"),
])
def test_main(monkeypatch, capsys, saisie, attendu):
    sortie = lancer_main(monkeypatch, capsys, [saisie])
    assert attendu in sortie