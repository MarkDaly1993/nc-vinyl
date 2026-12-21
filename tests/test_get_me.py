# tests/test_get_me.py
import jwt
from utils.config import get_secret, ALGORITHM


def make_token(sub):
    return jwt.encode({"sub": str(sub)}, get_secret(), algorithm=ALGORITHM)


def auth_header(token):
    return {"Authorization": f"Bearer {token}"}


def test_me_returns_current_user(client):
    response = client.get("/api/me", headers=auth_header(make_token(1)))

    assert response.status_code == 200
    user = response.json()["user"]
    assert user["user_id"] == 1
    assert "username" in user
    assert "email" in user
    assert "is_public" in user


def test_me_without_token_returns_401(client):
    response = client.get("/api/me")

    assert response.status_code == 401


def test_me_with_invalid_token_returns_401(client):
    response = client.get("/api/me", headers=auth_header("not-a-real-token"))

    assert response.status_code == 401


def test_me_with_wrong_secret_returns_401(client):
    bad_token = jwt.encode({"sub": "1"}, "wrong-secret", algorithm=ALGORITHM)

    response = client.get("/api/me", headers=auth_header(bad_token))

    assert response.status_code == 401


def test_me_with_token_missing_sub_returns_401(client):
    token = jwt.encode({"name": "no sub"}, get_secret(), algorithm=ALGORITHM)

    response = client.get("/api/me", headers=auth_header(token))

    assert response.status_code == 401


def test_me_for_deleted_user_returns_404(client):
    response = client.get("/api/me", headers=auth_header(make_token(99999)))

    assert response.status_code == 404