import os
import uuid
import pytest
import requests
from dotenv import load_dotenv

load_dotenv()
BASE_URL = os.getenv("BASE_URL", "https://qa-scooter.education-services.ru")






@pytest.fixture
def courier():
    login = f"courier_{uuid.uuid4().hex[:8]}"
    courier_data = {
        "login": login,
        "password": "1234",
        "firstName": "Test",
    }

    response = requests.post(
        f"{BASE_URL}/api/v1/courier",
        json=courier_data,
        timeout=10
    )
    
    assert response.status_code == 201

    created_data = response.json()
    assert created_data == {"ok": True}



    auth_response = requests.post(
        f"{BASE_URL}/api/v1/courier/login",
        json={
            "login": login,
            "password": "1234"
        },
        timeout=10
    )
    auth_response.raise_for_status() 
    auth_data = auth_response.json()
    courier_id = auth_data["id"]  


    yield {
        "login": courier_data["login"],
        "password": courier_data["password"],
        "id": courier_id,
    }


    requests.delete(
          f"{BASE_URL}/api/v1/courier/{courier_id}",
          timeout=10
    )
