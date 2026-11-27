
import pytest

from calculatrice import Calculatrice


@pytest.fixture
def calc():
    return Calculatrice()