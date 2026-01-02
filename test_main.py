from fastapi.testclient import TestClient
from main import app

client = TestClient(app)
def test_root_endpoint():
    """test endpoint raiz"""
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()
    assert "Challenge" in response.json()["message"]

def test_progress_day_1():
    """ test para verificar progreso dia 1"""
    response = client.get("/progress/1")
    assert response.status_code == 200
    data = response.json()
    assert data["day"] == 1
    assert "1" in data["phase"]

def test_health_check():
    """ Test de salud del API"""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healty"

def test_device_data_post():
    """Test para enviar datos de dispositivo"""
    response = client.post("device/data?device_id=ESP32-001&temperature=23.5&humidity=65")
    assert response.status_code == 200
    data = response.json()
    assert data["device_id"] == "ESP32-001"
    assert data["temperature"] == 23.5