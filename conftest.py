import pytest
import requests
import random
import string
from datetime import datetime

# Базовый URL API
BASE_URL = "https://qa-scooter.praktikum-services.ru/api/v1"

@pytest.fixture
def courier_data():
    """Фикстура для генерации данных нового курьера"""
    def generate_random_string(length):
        letters = string.ascii_lowercase
        return ''.join(random.choice(letters) for i in range(length))
    
    return {
        "login": generate_random_string(10),
        "password": generate_random_string(10),
        "firstName": generate_random_string(10)
    }

@pytest.fixture
def registered_courier():
    """Фикстура создаёт курьера и возвращает его данные"""
    def generate_random_string(length):
        letters = string.ascii_lowercase
        return ''.join(random.choice(letters) for i in range(length))
    
    login = generate_random_string(10)
    password = generate_random_string(10)
    first_name = generate_random_string(10)
    
    payload = {
        "login": login,
        "password": password,
        "firstName": first_name
    }
    
    response = requests.post(f"{BASE_URL}/courier", data=payload)
    
    if response.status_code == 201:
        return {
            "login": login,
            "password": password,
            "firstName": first_name
        }
    return None

@pytest.fixture
def courier_id(registered_courier):
    """Фикстура возвращает ID созданного курьера после авторизации"""
    if registered_courier:
        login_payload = {
            "login": registered_courier["login"],
            "password": registered_courier["password"]
        }
        response = requests.post(f"{BASE_URL}/courier/login", data=login_payload)
        if response.status_code == 200:
            return response.json()["id"]
    return None

@pytest.fixture
def delete_courier():
    """Фикстура для удаления курьера после теста"""
    courier_ids = []
    
    def _delete_courier(courier_id):
        courier_ids.append(courier_id)
    
    yield _delete_courier
    
    for courier_id in courier_ids:
        requests.delete(f"{BASE_URL}/courier/{courier_id}")