from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)  # sans "with" : la base n'est pas ouverte


def test_alive_without_database():
    assert client.get("/healthz").status_code == 200


def test_not_ready_without_database():
    assert client.get("/readyz").status_code == 503
