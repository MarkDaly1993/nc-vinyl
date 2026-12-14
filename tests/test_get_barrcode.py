import json


def test_get_barrcode_returns_a_200_if_successful(client):
    response = client.get("api/barrcode/0254788524")
    assert response.status_code== 200

def test_get_a_400_if_barrcod_is_not_digits(client):
    response = client.get("api/barrcode/abc")
    assert response.status_code == 400

def test_get_a_400_if_barcode_is_not_long_enought(client):
    response = client.get("api/barrcode/123")
    assert response.status_code == 400

def test_get_a_404_if_the_barrcode_is_not_found(client):
    response = client.get("api/barrcode/564289321")
    assert response.status_code == 404

def test_a_correct_barrcode_has_the_correct_title(client):
    response = client.get("api/barrcode/0254788524")
    body = response.json()
    assert body["records"][0]["title"] == "Ride The Lightning"

def test_a_correct_barracode_has_the_correct_artist(client):
    response = client.get("api/barrcode/0254788524")
    body = response.json()
    assert body["records"][0]["artist"] == "Metallica"

def test_a_correct_barrcode_with_multiple_matches_returns_all_those_results(client):
    response =client.get("api/barrcode/0254788524")
    body = response.json()
    assert len(body["records"]) > 1

