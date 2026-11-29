import os
import uuid

import pytest
import requests
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("BASE_URL")


@pytest.fixture
def courier():
    # Генерируем уникальный логин
    login = f"courier_{uuid.uuid4().hex[:8]}"

    courier_data = {
        "login": login,
        "password": "1234",
        "firstName": "Test",
    }

    # Создаем курьера
    response = requests.post(
        f"{BASE_URL}/api/v1/couriers",   # исправлен эндпоинт
        json=courier_data,
    )
    response.raise_for_status()   # проверяем, что создание прошло успешно


    created_data = response.json()

    courier_id = created_data["id"]    # получаем ID из ответа на создание

    # Передаем данные тестам
    yield {
        "login": courier_data["login"],
        "password": courier_data["password"],
        "id": courier_id,
    }

    # Удаляем курьера после теста
    requests.delete(f"{BASE_URL}/api/v1/couriers/{courier_id}")
    
    
