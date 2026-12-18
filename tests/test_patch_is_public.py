import jwt
from utils.config import get_secret, ALGORITHM


def make_token(sub):
    return jwt.encode({"sub": str(sub)}, get_secret(), algorithm=ALGORITHM)


def auth_header(token):
    return {"Authorization": f"Bearer {token}"}


def test_patching_false_changes_is_public_to_false(client):
    response = client.patch("/api/me/privacy", json={"is_public": False}, headers=auth_header(make_token(1)))

    assert response.status_code == 200
    user = response.json()
    assert user["user_id"] == 1
    assert user["is_public"] is False

def test_patching_true_changes_is_public_to_true(client):
    response = client.patch("/api/me/privacy", json={"is_public": True}, headers=auth_header(make_token(1)))

    assert response.status_code == 200
    user = response.json()
    assert user["user_id"] == 1
    assert user["is_public"] is True

def test_patching_with_non_boolean_returns_400(client):
    response = client.patch("/api/me/privacy", json={"is_public": "indubitably"}, headers=auth_header(make_token(1)))

    assert response.status_code == 400

def test_attempt_without_token_returns_401(client):
    response = client.patch("/api/me/privacy", json={"is_public": False},)

    assert response.status_code == 401