def test_get_collection_returns_200(client):
    response = client.get("api/users/1/collection")
    assert response.status_code == 200