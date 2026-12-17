import json

from routes.get_barcode import split_title


def test_get_barcode_returns_a_200_if_successful(client):
    response = client.get("api/barcode/0254788524")
    assert response.status_code== 200

def test_get_a_400_if_barcode_is_not_digits(client):
    response = client.get("api/barcode/abc")
    assert response.status_code == 400

def test_get_a_400_if_barcode_is_not_long_enought(client):
    response = client.get("api/barcode/123")
    assert response.status_code == 400

def test_get_a_404_if_the_barcode_is_not_found(client):
    response = client.get("api/barcode/564289321")
    assert response.status_code == 404

def test_a_correct_barcode_has_the_correct_title(client):
    response = client.get("api/barcode/0254788524")
    body = response.json()
    assert body["records"][0]["title"] == "Ride The Lightning"

def test_a_correct_barcode_has_the_correct_artist(client):
    response = client.get("api/barcode/0254788524")
    body = response.json()
    assert body["records"][0]["artist"] == "Metallica"

def test_a_correct_barcode_with_multiple_matches_returns_all_those_results(client):
    response =client.get("api/barcode/0254788524")
    body = response.json()
    assert len(body["records"]) > 1

def test_split_function_splits_name_correctly_when_given_artist_name_with_hyphen():
    data = "Jay-Z - An album title"
    split_data = split_title(data)
    assert split_data[0] == "Jay-Z"
    assert split_data[1] == "An album title"

def test_split_function_splits_name_correctly_when_given_artist_name_without_hyphen():
    data = "Megadeth - Symphony of destruction"
    split_data = split_title(data)
    assert split_data[0] == "Megadeth"
    assert split_data[1] == "Symphony of destruction"