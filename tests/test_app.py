import pytest
from fastapi.testclient import TestClient

from src import app as app_module


client = TestClient(app_module.app)


@pytest.fixture
def activity_with_duplicate_participant(monkeypatch):
    activity = {"participants": ["student@mergington.edu", "student@mergington.edu"]}
    monkeypatch.setitem(app_module.activities, "Test Activity", activity)
    return activity


def test_unregister_removes_participant(activity_with_duplicate_participant):
    response = client.delete(
        "/activities/Test%20Activity/signup",
        params={"email": "student@mergington.edu"},
    )

    assert response.status_code == 200
    assert activity_with_duplicate_participant["participants"] == []


def test_unregister_returns_not_found_for_missing_participant(activity_with_duplicate_participant):
    response = client.delete(
        "/activities/Test%20Activity/signup",
        params={"email": "missing@mergington.edu"},
    )

    assert response.status_code == 404
