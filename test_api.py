"""
Example test file for API endpoints
"""
import pytest
from fastapi.testclient import TestClient
from api.main import app

client = TestClient(app)


def test_root():
    """Test root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["message"] == "NutriLens API"


def test_health():
    """Test health endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_scan_health():
    """Test scan health endpoint"""
    response = client.get("/api/v1/scan/health")
    assert response.status_code == 200
    assert "models" in response.json()


@pytest.mark.asyncio
def test_get_meals():
    """Test get meals endpoint"""
    response = client.get("/api/v1/meals")
    assert response.status_code == 200
    assert "meals" in response.json() or "total" in response.json()
