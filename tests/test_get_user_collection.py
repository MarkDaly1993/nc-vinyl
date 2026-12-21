from custom_types.record_collection import Vinyl, UserCollection
from tests.test_patch_is_public import make_token

def test_get_collection_returns_200_when_sucessfull(client):
    response = client.get("api/users/1/collection")
    assert response.status_code == 200

def test_get_collection_returns_404_when_user_id_not_found(client):
    response = client.get("api/users/100000/collection")
    assert response.status_code == 404

def test_get_collection_returns_list_collection_dict(client):
    response = client.get("api/users/1/collection")
    UserCollection.model_validate(response.json())

def test_get_collection_returns_list_collection_dict_with_type_vinyl(client):
    response = client.get("api/users/1/collection")
    Vinyl.model_validate(response.json()["collection"][0])

def test_get_collection_returns_correct_vinyl_details_from_dummy_data(client):
    response = client.get("api/users/1/collection")
    assert response.json()["collection"][0]["artist"]== "Persuader, The"
    assert response.json()["collection"][0]["title"]== "Stockholm"
    assert response.json()["collection"][0]["year"]== 1999

def test_get_collection_returns_empty_list_for_user_with_no_vinyl(client):
    response = client.get("/api/users/4/collection")
    assert response.status_code == 200
    assert response.json()["collection"] == []

def test_get_collection_returns_400_for_non_numeric_id(client):
    response = client.get("/api/users/abc/collection")
    assert response.status_code == 400
    assert response.json()["detail"] == "User id must be a number"

def test_get_collection_404_returns_error_message(client):
    response = client.get("/api/users/1000000/collection")
    assert response.json() == {"detail": "User not found"}

def test_get_collection_returns_only_that_users_vinyl(client):
    response = client.get("/api/users/1/collection")
    collection = response.json()["collection"]
    assert len(collection) == 3

def test_get_collection_doesnt_return_private_users_collection(client):
    auth_headers = {'Authorization': f'Bearer {make_token(1)}'}
    response = client.get("/api/users/1/collection")
    assert len(response.json()['collection']) == 3
    client.patch("/api/me/privacy", json={"is_public": False}, headers=auth_headers)
    response_2 = client.get("/api/users/1/collection")
    assert response_2.status_code == 401
    assert response_2.json()['detail'] == 'Unauthorised: Private user profile'

def test_get_collection_DOES_return_private_user_collection_when_they_are_the_logged_in_user(client):
    auth_headers = {'Authorization': f'Bearer {make_token(1)}'}
    client.patch("/api/me/privacy", json={"is_public": False}, headers=auth_headers)
    response = client.get("/api/users/1/collection", headers=auth_headers)
    assert len(response.json()['collection']) == 3