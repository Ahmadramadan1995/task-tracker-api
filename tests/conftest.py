import pytest
from fastapi.testclient import TestClient

from app.main import app
from app import storage


@pytest.fixture(autouse=True)
def _reset_storage():
    storage._reset()
    yield
    storage._reset()


@pytest.fixture
def client():
    with TestClient(app) as c:
        yield c


@pytest.fixture
def created_task(client):
    payload = {"title": "fixture task"}
    r = client.post("/tasks", json=payload)
    assert r.status_code == 201
    return r.json()
