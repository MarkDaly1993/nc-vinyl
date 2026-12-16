import os
import sys
from fastapi.testclient import TestClient
import pytest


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