import jwt

from custom_types.record_collection import Vinyl
from utils.config import ALGORITHM, get_secret

path = "api/feed"


def test_get_feed_returns_200_when_succesful(client):
    response = client.get(path)
    assert response.status_code == 200


def test_get_feed_returns_correct_feed_item_stucture(client):
    response = client.get(path)
    assert len(response.json()) > 0
    assert "id" in response.json()[0]
    assert "date_added" in response.json()[0]
    assert "vinyl" in response.json()[0]


def test_get_feed_returns_correct_vinyl_details(client):
    response = client.get(path)
    assert response.json()[0]["vinyl"]["artist"] == "Persuader, The"
    assert response.json()[0]["vinyl"]["title"] == "Stockholm"
    assert response.json()[0]["vinyl"]["year"] == 1999


def test_get_feed_returns_records_in_date_order(client, feed_test_data):
    response = client.get(path)
    dates = [item["date_added"] for item in response.json()]
    assert dates == sorted(dates, reverse=True)


def test_invalid_record_id_returns_an_item_with_empty_vinyl(client, feed_test_data):
    response = client.get(path)
    assert any(item["vinyl"] is None for item in response.json())


def test_get_feed_returns_user_id(client, feed_test_data):
    response = client.get(path)
    assert response.json()[0]["user_id"] == 1
