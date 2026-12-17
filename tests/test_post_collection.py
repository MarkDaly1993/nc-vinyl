def test_post_collection_returns_201_response(client, auth_for):
    response = client.post("/api/me/collection", json={"record_id": 32043096}, headers=auth_for(1))
    assert response.status_code == 201

def test_second_user_second_record_id(client, auth_for):
    response = client.post("/api/me/collection", json={"record_id": 8617629}, headers=auth_for(3))
    assert response.status_code == 201

def test_post_collection_without_token_returns_401(client):
    response = client.post("/api/me/collection", json={"record_id": 32043096})
    assert response.status_code == 401

def test_post_collection_for_deleted_user_returns_404(client, auth_for):
    response = client.post("/api/me/collection", json={"record_id": 32043096}, headers=auth_for(999))
    assert response.status_code == 404

def test_post_same_record_twice_returns_409(client, auth_for):
    headers = auth_for(1)
    client.post("/api/me/collection", json={"record_id": 32043096}, headers=headers)
    response = client.post("/api/me/collection", json={"record_id": 32043096}, headers=headers)
    assert response.status_code == 409

def test_what_response_body_returns(client, auth_for):
    response = client.post("/api/me/collection", json={"record_id": 8617629}, headers=auth_for(2))
    body = response.json()
    assert body["user_id"] == 2
    assert body["record"]["record_id"] == 8617629
    assert body["record"]["title"] == "Ride The Lightning"