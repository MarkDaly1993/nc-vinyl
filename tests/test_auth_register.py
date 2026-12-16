
new_users = {
    "new_user_one": {"name": "Robert Pattinson", "email": "rpatzzz@fakemail.com", "password": "twilight4life", "address": "10 Downing Street"},
    "new_user_two": {"name": "Florence Pugh", "email": "flopugh@fakemail.com", "password": "password123", "address": "10 Downing Street"},
    "new_user_three": {"name": "David Beckham", "email": "dbecks@fakemail.com", "password": "password123", "address": "10 Downing Street"}
    }

def test_auth_register_creates_user_and_returns_201(client):
    response = client.post("/api/auth/register", json=new_users["new_user_one"])
    assert response.status_code == 201

def test_auth_register_does_not_return_password_in_response(client):
    response = client.post("/api/auth/register", json=new_users["new_user_two"])
    json = response.json()
    assert "password" not in json

def test_auth_register_returns_409_for_email_already_in_use(client):
    response = client.post("/api/auth/register", json=new_users["new_user_one"])
    assert response.status_code == 409

def test_auth_register_returns_400_for_empty_fields(client):
    response = client.post("/api/auth/register", json={})
    assert response.status_code == 400