import pytest
from fastapi.testclient import TestClient

from api_integration_test import app
from calculatrice import Calculatrice


@pytest.fixture
def calc():
    return Calculatrice()


@pytest.fixture
def client():
    return TestClient(app)
