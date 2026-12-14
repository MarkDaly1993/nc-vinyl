def test_get_barrcode_returns_a_200_if_successful(client):
    response = client.get("api/barrcode/0254788524")
    assert response.status_code== 200