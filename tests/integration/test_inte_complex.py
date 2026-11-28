import pytest

TWO_OPERAND_ROUTES = [
    "/addition",
    "/soustraction",
    "/multiplication",
    "/division",
    "/puissance",
]


@pytest.mark.parametrize("route", ["/addition", "/multiplication"])
def test_infinite_result_returns_400(client, route):
    response = client.post(route, json={"a": 1e308, "b": 1e308})
    assert response.status_code == 400


def test_power_negative_base_fractional_exponent(client):
    response = client.post("/puissance", json={"a": -8, "b": 0.5})
    assert response.status_code == 400


@pytest.mark.parametrize("route", TWO_OPERAND_ROUTES)
@pytest.mark.parametrize("body", [
    {"a": "5", "b": 2},
    {"a": 5, "b": None},
    {"a": 5, "b": True},
    {"a": 5},
    {},
])
def test_invalid_data_returns_422(client, route, body):
    assert client.post(route, json=body).status_code == 422


@pytest.mark.parametrize("body", [
    {},
    {"a": "16"},
    {"a": None},
    {"a": True},
])
def test_square_root_invalid_data(client, body):
    assert client.post("/racine_carree", json=body).status_code == 422


def test_malformed_json(client):
    response = client.post(
        "/addition",
        content="this is not json",
        headers={"content-type": "application/json"},
    )
    assert response.status_code == 422


@pytest.mark.xfail(reason="extra fields are currently accepted")
def test_extra_field_is_rejected(client):
    response = client.post("/addition", json={"a": 1, "b": 2, "c": 3})
    assert response.status_code == 422


def test_response_format(client):
    response = client.post("/addition", json={"a": 1, "b": 2})
    assert response.headers["content-type"] == "application/json"
    assert set(response.json().keys()) == {"resultat"}


def test_error_response_format(client):
    response = client.post("/division", json={"a": 1, "b": 0})
    assert response.headers["content-type"] == "application/json"
    assert set(response.json().keys()) == {"detail"}


@pytest.mark.parametrize("operation, a, b", [
    ("addition", 2, 3),
    ("soustraction", 5, 8),
    ("multiplication", 4, -2),
    ("division", 7, 2),
    ("puissance", 2, 10),
])
def test_api_matches_calculator(client, calc, operation, a, b):
    expected = getattr(calc, operation)(a, b)
    response = client.post(f"/{operation}", json={"a": a, "b": b})
    assert response.json()["resultat"] == expected


def test_documentation_available(client):
    assert client.get("/docs").status_code == 200
    assert client.get("/openapi.json").status_code == 200


def test_all_routes_documented(client):
    paths = set(client.get("/openapi.json").json()["paths"].keys())
    expected = set(TWO_OPERAND_ROUTES) | {"/racine_carree"}
    assert expected <= paths