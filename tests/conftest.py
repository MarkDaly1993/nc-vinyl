import os
import sys
from fastapi.testclient import TestClient
import pytest
from db.connection import get_connection


os.environ["ENV"] = 'test'
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from db.seed import seed
from db.connection import get_connection

from main import app

@pytest.fixture(autouse=True)
def seed_test_db():
    connection = get_connection() 
    try:
        seed(connection)
    finally:
        connection.close()

@pytest.fixture
def client():
    return TestClient(app)

import jwt
from utils.config import get_secret, ALGORITHM

@pytest.fixture
def auth_for():
    def _auth(user_id):
        token = jwt.encode({"sub": str(user_id)}, get_secret(), algorithm=ALGORITHM)
        return {"Authorization": f"Bearer {token}"}
    return _auth

@pytest.fixture
def feed_test_data():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO users_record_collections
        (user_id, record_id, date_added)
        VALUES
        (1, 1001, '2026-12-16T14:30:00+00:00'),
        (1, 1002, '2026-12-15T09:45:00+00:00'),
        (1, 1111111111, '2026-12-17T18:20:00+00:00');
    """) # update the timestamp of the final row to a time after your current day for testing to work
    conn.commit()

    yield
    print("cleaning up feed")

    cursor.execute("""
        DELETE FROM users_record_collections
        WHERE record_id IN (1001, 1002, 1111111111);
    """)

    conn.commit()
    cursor.close()
    conn.close()