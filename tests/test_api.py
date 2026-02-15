import pytest
from fastapi.testclient import TestClient
from auroraapex.api.app import app

client = TestClient(app)

def test_get_inventory():
    response = client.get("/inventory")
    assert response.status_code == 200
    assert "data" in response.json()

def test_get_demand_forecast():
    response = client.get("/demand-forecast")
    assert response.status_code == 200
    assert "data" in response.json()

def test_optimize_route():
    payload = {
        "start_location": "Location A",
        "end_location": "Location B"
    }
    response = client.post("/route-optimization", json=payload)
    assert response.status_code == 200
    assert "optimized_route" in response.json()

def test_get_supplier_status():
    response = client.get("/supplier-status")
    assert response.status_code == 200
    assert "data" in response.json()