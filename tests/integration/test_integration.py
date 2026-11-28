import pytest

@pytest.mark.parametrize("route, corps, attendu", [
    ("/addition", {"a": 2, "b": 3}, 5),
    ("/addition", {"a": 0.1, "b": 0.2}, pytest.approx(0.3)),
    ("/soustraction", {"a": 5, "b": 8}, -3),
    ("/multiplication", {"a": 4, "b": -2}, -8),
    ("/division", {"a": 7, "b": 2}, 3.5),
    ("/puissance", {"a": 2, "b": 10}, 1024),
    ("/racine_carree", {"a": 16}, 4),
])
def test_operations_valides(client, route, corps, attendu):
    reponse = client.post(route, json=corps)
    assert reponse.status_code == 200
    assert reponse.json() == {"resultat": attendu}



@pytest.mark.parametrize("route, corps", [
    ("/division", {"a": 5, "b": 0}),
    ("/racine_carree", {"a": -4}),
    ("/puissance", {"a": 10.0, "b": 1000}),
])
def test_erreurs_metier_renvoient_400(client, route, corps):
    reponse = client.post(route, json=corps)
    assert reponse.status_code == 400
    assert "detail" in reponse.json()


def test_message_division_par_zero(client):
    reponse = client.post("/division", json={"a": 5, "b": 0})
    assert "Division by zero" in reponse.json()["detail"]

@pytest.mark.parametrize("corps", [
    {"a": "5", "b": 2},      
    {"a": None, "b": 2},    
    {"a": True, "b": 2},     
    {"a": 5},               
    {},                     
])
def test_donnees_invalides_renvoient_422(client, corps):
    reponse = client.post("/addition", json=corps)
    assert reponse.status_code == 422

def test_route_inconnue(client):
    assert client.post("/modulo", json={"a": 1, "b": 2}).status_code == 404


def test_mauvaise_methode_http(client):
    assert client.get("/addition").status_code == 405

def test_requetes_independantes(client):
    client.post("/addition", json={"a": 1, "b": 1})
    reponse = client.post("/multiplication", json={"a": 3, "b": 3})
    assert reponse.json() == {"resultat": 9}
