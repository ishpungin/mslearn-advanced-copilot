from main import app
from fastapi.testclient import TestClient

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200


def test_countries():
    response = client.get("/countries")
    assert response.status_code == 200
    assert sorted(response.json()) == ["England", "France", "Germany", "Italy", "Peru", "Portugal", "Spain"]


def test_country_cities():
    response = client.get("/countries/England/cities")
    assert response.status_code == 200
    cities = response.json()
    assert isinstance(cities, list)
    assert len(cities) > 0
    assert "London" in cities
    assert "Liverpool" not in cities


def test_monthly_average():
    response = client.get("/countries/England/London/January")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, dict)
    assert "high" in data and  "low" in data 
    # assert "temperature_celsius" in data or "humidity" in data or "precipitation_mm" in data