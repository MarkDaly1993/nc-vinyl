import os
import sys
from fastapi.testclient import TestClient
import pytest

os.environ["ENV"] = 'test'
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from main import app

@pytest.fixture
def client():
    return TestClient(app)