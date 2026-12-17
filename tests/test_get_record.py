
def test_get_record_returns_200(client):
    response = client.get("api/records/249504")
    assert response.status_code == 200

def test_get_record_returns_400(client):
    response = client.get("api/records/abcdef")
    assert response.status_code == 400

def test_get_record_returns_404(client):
    response = client.get("api/records/999999999")
    assert response.status_code == 404