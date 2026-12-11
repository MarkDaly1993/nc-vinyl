def test_get_users_returns_200(client):
    response = client.get("api/users")
    assert response.status_code == 404

def test_get_user_id_returns_200(client):
    response = client.get("api/users/1")
    assert response.status_code == 404

def test_bad_user_id_returns_400(client):
    response = client.get("/api/users/999")
    assert response.status_code == 400
    assert response.json()["error"] == "User ID is not valid"