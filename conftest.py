import pytest
import requests
import random
import string
from datetime import datetime
from data import BASE_URL

@pytest.fixture
def generate_courier_data():
    """Фикстура для генерации данных курьера"""
    def _generate():
        letters = string.ascii_lowercase
        return {
            "login": ''.join(random.choice(letters) for i in range(10)),
            "password": ''.join(random.choice(letters) for i in range(10)),
            "firstName": ''.join(random.choice(letters) for i in range(10))
        }
    return _generate

@pytest.fixture
def create_courier():
    """
    Фикстура для создания курьера.
    Возвращает ID созданного курьера.
    """
    def _create(courier_data):
        response = requests.post(f"{BASE_URL}/courier", data=courier_data)
        assert response.status_code == 201, f"Не удалось создать курьера: {response.text}"
        assert response.json() == {"ok": True}
            
        # Получаем ID курьера
        login_response = requests.post(
            f"{BASE_URL}/courier/login",
            data={"login": courier_data["login"], "password": courier_data["password"]}
        )
        assert login_response.status_code == 200, "Не удалось авторизоваться"
            
        return login_response.json()["id"]
    return _create

@pytest.fixture
def delete_courier():
    """
    Фикстура для удаления курьера по ID.
    """
    def _delete(courier_id):
        response = requests.delete(f"{BASE_URL}/courier/{courier_id}")
        assert response.status_code == 200, f"Не удалось удалить курьера {courier_id}"
    return _delete

@pytest.fixture
def registered_courier(generate_courier_data, create_courier, delete_courier):
    """
    Фикстура создаёт курьера и гарантированно удаляет его после теста.
    Возвращает данные курьера и его ID.
    """
    data = generate_courier_data()
    courier_id = create_courier(data)
    
    yield {**data, "id": courier_id}
    
    # После теста гарантированно удаляем
    delete_courier(courier_id)

@pytest.fixture
def get_first_order():
    """
    Фикстура возвращает первый заказ из списка.
    Если заказов нет - тест падает.
    """
    response = requests.get(f"{BASE_URL}/orders", params={"limit": 1})
    assert response.status_code == 200, "Не удалось получить список заказов"
    
    orders = response.json()["orders"]
    assert len(orders) > 0, "В системе нет ни одного заказа для тестирования структуры"
    
    return orders[0]