import os
import pytest
import requests
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("BASE_URL")


@pytest.mark.parametrize(
    "payload, expected_status, expected_message",
    [
        # Без логина
        (
            {"login": '', "password": "1234"},
            400,
            "Недостаточно данных для входа"
        ),
        # Без пароля
        (
            {"login": "any_login", "password": ''},
            400,
            "Недостаточно данных для входа"
        ),
        # Несуществующая пара логин/пароль
        (
            {"login": "unknown", "password": "wrong"},
            404,
            "Учетная запись не найдена"
        ),
    ]
)
def test_courier_login_negative(payload, expected_status, expected_message):
    """Негативные сценарии логина курьера"""
    response = requests.post(f"{BASE_URL}/api/v1/courier/login", json=payload)

    assert response.status_code == expected_status
    assert response.json()["message"] == expected_message

def test_courier_can_login(courier):
    """Позитивный сценарий: успешная авторизация курьера"""
    response = requests.post(
        f"{BASE_URL}/api/v1/courier/login",
        json={"login": courier["login"], "password": courier["password"]}
    )

    assert response.status_code == 200
    body = response.json()
    assert "id" in body
    assert isinstance(body["id"], int)

