
def test_login_success(client):
    response = client.post("api/auth/login", json={"email": "test_user_1@email.com", "password": "pwd"})
    assert response.status_code == 200

def test_incorrect_email_and_incorrect_password_return_401(client):
    email_response = client.post("/api/auth/login", json={"email": "orsonwelles@hotmail.com", "password": "password1"})
    assert email_response.status_code == 401

    password_response = client.post("/api/auth/login", json={"email": "user1@test.com", "password": "champagne"})
    assert password_response.status_code == 401

def test_empty_email_and_empty_password_fields_return_400(client):
    empty_email_response = client.post("/api/auth/login", json={"password": "password1"})
    assert empty_email_response.status_code == 400

    empty_password_response = client.post("/api/auth/login", json={"email": "user1@test.com"})
    assert empty_password_response.status_code == 400