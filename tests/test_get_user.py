def test_get_users_returns_200(client):
    response = client.get("/api/users")
    assert response.status_code == 200

def test_get_user_id_returns_200(client):
    response = client.get("/api/users/1")
    assert response.status_code == 200

def test_bad_user_id_returns_404(client):
    response = client.get("/api/users/999")
    assert response.status_code == 404

def test_get_users_returns_list(client):
    response = client.get("/api/users")
    user_dict = response.json()
    assert isinstance(user_dict["users"], list) == True

def test_invalid_user_id_return_400(client):
    response = client.get("/api/users/abc")
    assert response.status_code == 400
    assert response.json()["detail"] == "User ID is not valid"

def test_float_as_user_id_returns_400(client):
    response = client.get("/api/users/1.5")
    assert response.status_code == 400

def test_negative_number_as_user_id_returns_400(client):
    response = client.get("/api/users/-1")
    assert response.status_code == 400

def test_zero_as_user_id_returns_400(client):
    response = client.get("/api/users/0")
    assert response.status_code == 400