
def test_post_collection_returns_201_response(client):
    response = client.post("/api/1/collection", json={"record_id": 32043096})
    assert response.status_code == 201

def test_second_user_second_record_id(client):
    response = client.post("/api/3/collection", json={"record_id": 8617629})
    assert response.status_code == 201

def test_invalid_user_id_returns_404_response(client):
    response = client.post("/api/999/collection", json={"record_id": 32043096})
    assert response.status_code == 404

    response = client.post("/api/-5/collection", json={"record_id": 32043096})
    assert response.status_code == 400

    response = client.post("/api/abc/collection", json={"record_id": 32043096})
    assert response.status_code == 400

def test_what_response_body_returns(client):
    response = client.post("/api/2/collection", json={"record_id": 8617629})
    body = response.json()
    assert body["user_id"] == 2
    assert body["record"]["record_id"] == 8617629
    assert body["record"]["title"] == "Ride The Lightning"