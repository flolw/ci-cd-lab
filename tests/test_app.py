import pytest

from app import add, create_app


@pytest.fixture()
def client():
    app = create_app()
    app.config.update(TESTING=True)
    return app.test_client()


def test_health_returns_ok(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json()["status"] == "ok"


def test_add_function():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0


def test_sum_endpoint(client):
    response = client.get("/api/sum?a=2&b=3.5")
    assert response.status_code == 200
    assert response.get_json()["result"] == 5.5


def test_sum_endpoint_bad_input(client):
    response = client.get("/api/sum?a=x&b=1")
    assert response.status_code == 400
