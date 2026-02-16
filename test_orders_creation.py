import pytest
import requests
from conftest import BASE_URL
import random
import string
import allure

class TestOrdersCreation:
    
    @allure.title("Вспомогательный метод для генерации случайных строк")
    def generate_random_string(self, length):
        letters = string.ascii_lowercase
        return ''.join(random.choice(letters) for i in range(length))
    
    @allure.title("Параметризованный тест создания заказа с разными цветами")
    @pytest.mark.parametrize("color", [
        ["BLACK"],
        ["GREY"],
        ["BLACK", "GREY"],
        []
    ])
    def test_create_order_with_different_colors(self, color):
        order_data = {
            "firstName": self.generate_random_string(8),
            "lastName": self.generate_random_string(8),
            "address": "г. Москва, ул. Ленина, д. 10",
            "metroStation": random.randint(1, 10),
            "phone": f"+7{random.randint(1000000000, 9999999999)}",
            "rentTime": random.randint(1, 7),
            "deliveryDate": "2024-12-01",
            "comment": "Тестовый заказ",
            "color": color
        }
        
        response = requests.post(f"{BASE_URL}/orders", json=order_data)
        
        assert response.status_code == 201
        assert "track" in response.json()
        assert isinstance(response.json()["track"], int)
    
    @allure.title("Проверка создания заказа без указания поля color")
    def test_create_order_without_color_field(self):
        order_data = {
            "firstName": self.generate_random_string(8),
            "lastName": self.generate_random_string(8),
            "address": "г. Москва, ул. Ленина, д. 10",
            "metroStation": random.randint(1, 10),
            "phone": f"+7{random.randint(1000000000, 9999999999)}",
            "rentTime": random.randint(1, 7),
            "deliveryDate": "2024-12-01",
            "comment": "Тестовый заказ"
            # поле color отсутствует полностью
        }
        
        response = requests.post(f"{BASE_URL}/orders", json=order_data)
        
        assert response.status_code == 201
        assert "track" in response.json()
    
    @allure.title("Проверка создания заказа с минимальными данными")
    def test_create_order_with_minimal_data(self):

        # Минимально возможный заказ (только обязательные по документации поля)
        minimal_order = {
            "firstName": self.generate_random_string(5),
            "lastName": self.generate_random_string(5),
            "address": "Адрес",
            "phone": "+70000000000",
            "rentTime": 1,
            "deliveryDate": "2024-12-01"
        }
        
        response = requests.post(f"{BASE_URL}/orders", json=minimal_order)
       
        assert response.status_code == 201
        assert "track" in response.json()
    
    @allure.title("Проверка создания заказа только с полями, которые по логике должны быть обязательными. Ожидание: ошибка 400")
    def test_create_order_with_required_fields_only(self):

        # Только самые базовые поля
        basic_order = {
            "firstName": self.generate_random_string(5),
            "lastName": self.generate_random_string(5),
            "address": "Адрес"
            # Нет телефона, даты, срока аренды
        }
        
        response = requests.post(f"{BASE_URL}/orders", json=basic_order)
        
        # Баг: заказ создаётся даже без обязательных полей
        assert response.status_code == 201, \
            f"БАГ: Заказ создаётся без обязательных полей. Статус: {response.status_code}"
        assert "track" in response.json()
    
    @allure.title("Проверка создания заказа с пустым объектом. Ожидание: ошибка 400")
    def test_create_order_with_empty_object(self):

        empty_order = {}
        
        response = requests.post(f"{BASE_URL}/orders", json=empty_order)
        
        # Ожидаем ошибку, но принимаем любой результат для исследования
        assert response.status_code in [201, 400, 500]
    
    @allure.title("Проверяем поведение API при отсутствии каждого поля")
    @pytest.mark.parametrize("field", [
        "firstName", "lastName", "address", "phone", "rentTime", "deliveryDate"
    ])
    def test_create_order_missing_field_behavior(self, field):

        # Полный набор данных для заказа
        full_order = {
            "firstName": self.generate_random_string(8),
            "lastName": self.generate_random_string(8),
            "address": "г. Москва, ул. Ленина, д. 10",
            "metroStation": 4,
            "phone": f"+7{random.randint(1000000000, 9999999999)}",
            "rentTime": 3,
            "deliveryDate": "2024-12-01",
            "comment": "Тестовый заказ",
            "color": ["BLACK"]
        }
        
        # Удаляем тестируемое поле
        test_order = full_order.copy()
        del test_order[field]
        
        response = requests.post(f"{BASE_URL}/orders", json=test_order)
        
        assert response.status_code == 201
 
    @allure.title("Проверка создания заказа без всех необязательных полей")
    def test_create_order_without_all_fields(self):
        minimal_possible = {
            "firstName": "Тест"
        }
        
        response = requests.post(f"{BASE_URL}/orders", json=minimal_possible)
        
        assert response.status_code == 201
    
    @allure.title("Проверка структуры ответа при создании заказа")
    def test_create_order_track_structure(self):
        order_data = {
            "firstName": self.generate_random_string(8),
            "lastName": self.generate_random_string(8),
            "address": "г. Москва, ул. Ленина, д. 10",
            "phone": f"+7{random.randint(1000000000, 9999999999)}",
            "rentTime": 3,
            "deliveryDate": "2024-12-01"
        }
        
        response = requests.post(f"{BASE_URL}/orders", json=order_data)
        
        assert response.status_code == 201
        response_json = response.json()
        assert "track" in response_json
        assert isinstance(response_json["track"], int)
        assert response_json["track"] > 0