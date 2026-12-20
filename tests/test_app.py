import pytest

from app.app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_health_returns_ok(client):
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.get_json() == {"status": "ok"}


def test_index_mentions_environment(client, monkeypatch):
    monkeypatch.setenv("APP_ENV", "staging")
    resp = client.get("/")
    assert resp.status_code == 200
    assert "staging" in resp.get_json()["message"]


def test_version_reads_env_vars(client, monkeypatch):
    monkeypatch.setenv("APP_ENV", "prod")
    monkeypatch.setenv("APP_VERSION", "abc1234")
    data = client.get("/version").get_json()
    assert data["environment"] == "prod"
    assert data["version"] == "abc1234"
