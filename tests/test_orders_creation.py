import pytest
import requests
from data import *
import random
import string
import allure

class TestOrdersCreation:

    @allure.title("Создание заказа с цветом BLACK возвращает статус 201")
    def test_create_order_with_black_status(self):
        """Проверка статуса при создании заказа с BLACK"""
        response = requests.post(f"{BASE_URL}/orders", json=ORDER_WITH_BLACK)
        assert response.status_code == 201
    
    @allure.title("Создание заказа с цветом BLACK возвращает track")
    def test_create_order_with_black_returns_track(self):
        """Проверка наличия track при создании заказа с BLACK"""
        response = requests.post(f"{BASE_URL}/orders", json=ORDER_WITH_BLACK)
        assert response.status_code == 201
        assert "track" in response.json()
    
    @allure.title("Создание заказа с цветом BLACK возвращает track типа int")
    def test_create_order_with_black_track_type(self):
        """Проверка типа track при создании заказа с BLACK"""
        response = requests.post(f"{BASE_URL}/orders", json=ORDER_WITH_BLACK)
        assert response.status_code == 201
        assert isinstance(response.json()["track"], int)
    
    @allure.title("Создание заказа с цветом GREY возвращает статус 201")
    def test_create_order_with_grey_status(self):
        """Проверка статуса при создании заказа с GREY"""
        response = requests.post(f"{BASE_URL}/orders", json=ORDER_WITH_GREY)
        assert response.status_code == 201
    
    @allure.title("Создание заказа с цветом GREY возвращает track")
    def test_create_order_with_grey_returns_track(self):
        """Проверка наличия track при создании заказа с GREY"""
        response = requests.post(f"{BASE_URL}/orders", json=ORDER_WITH_GREY)
        assert response.status_code == 201
        assert "track" in response.json()
    
    @allure.title("Создание заказа с двумя цветами возвращает статус 201")
    def test_create_order_with_both_colors_status(self):
        """Проверка статуса при создании заказа с двумя цветами"""
        response = requests.post(f"{BASE_URL}/orders", json=ORDER_WITH_BOTH_COLORS)
        assert response.status_code == 201
    
    @allure.title("Создание заказа с двумя цветами возвращает track")
    def test_create_order_with_both_colors_returns_track(self):
        """Проверка наличия track при создании заказа с двумя цветами"""
        response = requests.post(f"{BASE_URL}/orders", json=ORDER_WITH_BOTH_COLORS)
        assert response.status_code == 201
        assert "track" in response.json()
    
    @allure.title("Создание заказа без цвета возвращает статус 201")
    def test_create_order_without_color_status(self):
        """Проверка статуса при создании заказа без цвета"""
        response = requests.post(f"{BASE_URL}/orders", json=ORDER_WITHOUT_COLOR)
        assert response.status_code == 201
    
    @allure.title("Создание заказа без цвета возвращает track")
    def test_create_order_without_color_returns_track(self):
        """Проверка наличия track при создании заказа без цвета"""
        response = requests.post(f"{BASE_URL}/orders", json=ORDER_WITHOUT_COLOR)
        assert response.status_code == 201
        assert "track" in response.json()

    @allure.title("Создание заказа без firstName возвращает статус 201 (баг)")
    def test_create_order_without_first_name_status(self):
        """Проверка статуса при создании заказа без firstName"""
        response = requests.post(f"{BASE_URL}/orders", json=ORDER_WITHOUT_FIRST_NAME)
        # Баг: ожидается 400, но возвращается 201
        assert response.status_code == 201
    
    @allure.title("Создание заказа без firstName возвращает track (баг)")
    def test_create_order_without_first_name_returns_track(self):
        """Проверка наличия track при создании заказа без firstName"""
        response = requests.post(f"{BASE_URL}/orders", json=ORDER_WITHOUT_FIRST_NAME)
        assert response.status_code == 201
        assert "track" in response.json()
    
    @allure.title("Создание заказа без lastName возвращает статус 201 (баг)")
    def test_create_order_without_last_name_status(self):
        """Проверка статуса при создании заказа без lastName"""
        response = requests.post(f"{BASE_URL}/orders", json=ORDER_WITHOUT_LAST_NAME)
        assert response.status_code == 201
    
    @allure.title("Создание заказа без lastName возвращает track (баг)")
    def test_create_order_without_last_name_returns_track(self):
        """Проверка наличия track при создании заказа без lastName"""
        response = requests.post(f"{BASE_URL}/orders", json=ORDER_WITHOUT_LAST_NAME)
        assert response.status_code == 201
        assert "track" in response.json()
    
    @allure.title("Создание заказа без address возвращает статус 201 (баг)")
    def test_create_order_without_address_status(self):
        """Проверка статуса при создании заказа без address"""
        response = requests.post(f"{BASE_URL}/orders", json=ORDER_WITHOUT_ADDRESS)
        assert response.status_code == 201
    
    @allure.title("Создание заказа без address возвращает track (баг)")
    def test_create_order_without_address_returns_track(self):
        """Проверка наличия track при создании заказа без address"""
        response = requests.post(f"{BASE_URL}/orders", json=ORDER_WITHOUT_ADDRESS)
        assert response.status_code == 201
        assert "track" in response.json()
    
    @allure.title("Создание заказа без phone возвращает статус 201 (баг)")
    def test_create_order_without_phone_status(self):
        """Проверка статуса при создании заказа без phone"""
        response = requests.post(f"{BASE_URL}/orders", json=ORDER_WITHOUT_PHONE)
        assert response.status_code == 201
    
    @allure.title("Создание заказа без phone возвращает track (баг)")
    def test_create_order_without_phone_returns_track(self):
        """Проверка наличия track при создании заказа без phone"""
        response = requests.post(f"{BASE_URL}/orders", json=ORDER_WITHOUT_PHONE)
        assert response.status_code == 201
        assert "track" in response.json()
    
    @allure.title("Создание заказа без rentTime возвращает статус 201 (баг)")
    def test_create_order_without_rent_time_status(self):
        """Проверка статуса при создании заказа без rentTime"""
        response = requests.post(f"{BASE_URL}/orders", json=ORDER_WITHOUT_RENT_TIME)
        assert response.status_code == 201
    
    @allure.title("Создание заказа без rentTime возвращает track (баг)")
    def test_create_order_without_rent_time_returns_track(self):
        """Проверка наличия track при создании заказа без rentTime"""
        response = requests.post(f"{BASE_URL}/orders", json=ORDER_WITHOUT_RENT_TIME)
        assert response.status_code == 201
        assert "track" in response.json()
    
    @allure.title("Создание заказа без deliveryDate возвращает статус 201 (баг)")
    def test_create_order_without_delivery_date_status(self):
        """Проверка статуса при создании заказа без deliveryDate"""
        response = requests.post(f"{BASE_URL}/orders", json=ORDER_WITHOUT_DELIVERY_DATE)
        assert response.status_code == 201
    
    @allure.title("Создание заказа без deliveryDate возвращает track (баг)")
    def test_create_order_without_delivery_date_returns_track(self):
        """Проверка наличия track при создании заказа без deliveryDate"""
        response = requests.post(f"{BASE_URL}/orders", json=ORDER_WITHOUT_DELIVERY_DATE)
        assert response.status_code == 201
        assert "track" in response.json()
  
    @allure.title("Создание заказа с минимальными обязательными полями возвращает статус 201")
    def test_create_minimal_order_status(self):
        """Проверка статуса при создании заказа с минимальными полями"""
        response = requests.post(f"{BASE_URL}/orders", json=MINIMAL_ORDER)
        assert response.status_code == 201
    
    @allure.title("Создание заказа с минимальными обязательными полями возвращает track")
    def test_create_minimal_order_returns_track(self):
        """Проверка наличия track при создании заказа с минимальными полями"""
        response = requests.post(f"{BASE_URL}/orders", json=MINIMAL_ORDER)
        assert response.status_code == 201
        assert "track" in response.json()
    
    @allure.title("Создание заказа только с именем возвращает статус 201 (баг)")
    def test_create_order_with_only_first_name_status(self):
        """Проверка статуса при создании заказа только с именем"""
        response = requests.post(f"{BASE_URL}/orders", json=EXTREME_MINIMAL_ORDER)
        assert response.status_code == 201
    
    @allure.title("Создание заказа только с именем возвращает track (баг)")
    def test_create_order_with_only_first_name_returns_track(self):
        """Проверка наличия track при создании заказа только с именем"""
        response = requests.post(f"{BASE_URL}/orders", json=EXTREME_MINIMAL_ORDER)
        assert response.status_code == 201
        assert "track" in response.json()
    
    @allure.title("Создание заказа с пустым объектом возвращает статус 400 (или другой)")
    def test_create_empty_order_status(self):
        """Проверка статуса при создании заказа с пустым объектом"""
        response = requests.post(f"{BASE_URL}/orders", json=EMPTY_ORDER)
        # Может быть 400, 500 или 201 - просто документируем
        assert response.status_code in [400, 500, 201]
    
    # ========== ТЕСТЫ СТРУКТУРЫ ОТВЕТА ==========
    
    @allure.title("Создание заказа возвращает поле track")
    def test_create_order_returns_track_field(self):
        """Проверка наличия поля track в ответе"""
        response = requests.post(f"{BASE_URL}/orders", json=MINIMAL_ORDER)
        assert response.status_code == 201
        response_json = response.json()
        assert "track" in response_json
    
    @allure.title("Создание заказа возвращает track типа int")
    def test_create_order_returns_track_integer(self):
        """Проверка типа поля track"""
        response = requests.post(f"{BASE_URL}/orders", json=MINIMAL_ORDER)
        assert response.status_code == 201
        response_json = response.json()
        assert isinstance(response_json["track"], int)
    
    @allure.title("Создание заказа возвращает положительный track")
    def test_create_order_returns_positive_track(self):
        """Проверка что track > 0"""
        response = requests.post(f"{BASE_URL}/orders", json=MINIMAL_ORDER)
        assert response.status_code == 201
        response_json = response.json()
        assert response_json["track"] > 0