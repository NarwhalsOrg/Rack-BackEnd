import httpx
import pytest
from fastapi.testclient import TestClient

from app.api import app

client = TestClient(app)


def test_health_endpoint() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_calc_add_and_validation_error() -> None:
    ok = client.post("/calc/add", json={"a": 2, "b": 3})
    assert ok.status_code == 200
    assert ok.json() == {"result": 5.0}

    bad = client.post("/calc/add", json={"a": "not-a-number", "b": 3})
    assert bad.status_code == 422


def test_calc_divide_zero_returns_400() -> None:
    response = client.post("/calc/divide", json={"a": 10, "b": 0})
    assert response.status_code == 400


@pytest.mark.anyio
async def test_async_httpx_health() -> None:
    transport = httpx.ASGITransport(app=app)
    async with httpx.AsyncClient(transport=transport, base_url="http://test") as ac:
        response = await ac.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}