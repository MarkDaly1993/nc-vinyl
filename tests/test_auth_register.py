
new_users = {
    "new_user_one": {"name": "Robert Pattinson", "email": "rpatzzz@fakemail.com", "username": "robertp","password": "twilight4life", "address": "3160 Canyon Lake Dr, Los Angeles, CA", "is_public": True},
    "new_user_two": {"name": "Florence Pugh", "email": "flopugh@fakemail.com", "username": "flop", "password": "password123", "address": "3160 Canyon Lake Dr, Los Angeles, CA", "is_public": True},
    "new_user_three": {"name": "David Beckham", "email": "dbecks@fakemail.com", "username": "davidb", "password": "password123", "address": "3160 Canyon Lake Dr, Los Angeles, CA", "is_public": True},
    "new_user_four": {"name": "Robert Pattinson", "email": "rpatzzz@fakemail.com", "username": "robertp","password": "twilight4life", "address": "3160 Canyon Lake Dr, Los Angeles, CA", "is_public": True}
    }

def test_auth_register_creates_user_and_returns_201(client):
    response = client.post("/api/auth/register", json=new_users["new_user_one"])
    assert response.status_code == 201

def test_auth_register_does_not_return_password_in_response(client):
    response = client.post("/api/auth/register", json=new_users["new_user_two"])
    json = response.json()
    assert "password" not in json

def test_auth_register_returns_409_for_email_already_in_use(client):
    client.post("/api/auth/register", json=new_users["new_user_one"])

    response = client.post("/api/auth/register", json=new_users["new_user_four"])

    assert response.status_code == 409

def test_auth_register_returns_400_for_empty_fields(client):
    response = client.post("/api/auth/register", json={})
    assert response.status_code == 400