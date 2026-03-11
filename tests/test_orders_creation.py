import pytest
import requests
from data import *
import allure

class TestOrdersCreation:
 
    @allure.title("Создание заказа с цветом BLACK возвращает статус 201")
    def test_create_order_with_black_status(self):
        """Проверка статуса при создании заказа с BLACK"""
        with allure.step("Отправить запрос на создание заказа с цветом BLACK"):
            response = requests.post(f"{BASE_URL}/orders", json=ORDER_WITH_BLACK)
        
        with allure.step("Проверить статус код ответа"):
            assert response.status_code == 201

    @allure.title("Создание заказа с цветом GREY возвращает статус 201")
    def test_create_order_with_grey_status(self):
        """Проверка статуса при создании заказа с GREY"""
        with allure.step("Отправить запрос на создание заказа с цветом GREY"):
            response = requests.post(f"{BASE_URL}/orders", json=ORDER_WITH_GREY)
        
        with allure.step("Проверить статус код ответа"):
            assert response.status_code == 201
    
    @allure.title("Создание заказа с двумя цветами возвращает статус 201")
    def test_create_order_with_both_colors_status(self):
        """Проверка статуса при создании заказа с двумя цветами"""
        with allure.step("Отправить запрос на создание заказа с двумя цветами"):
            response = requests.post(f"{BASE_URL}/orders", json=ORDER_WITH_BOTH_COLORS)
        
        with allure.step("Проверить статус код ответа"):
            assert response.status_code == 201
    
    @allure.title("Создание заказа без цвета возвращает статус 201")
    def test_create_order_without_color_status(self):
        """Проверка статуса при создании заказа без цвета"""
        with allure.step("Отправить запрос на создание заказа без указания цвета"):
            response = requests.post(f"{BASE_URL}/orders", json=ORDER_WITHOUT_COLOR)
        
        with allure.step("Проверить статус код ответа"):
            assert response.status_code == 201

    @allure.title("Создание заказа без firstName возвращает статус 201 (баг)")
    def test_create_order_without_first_name_status(self):
        """Проверка статуса при создании заказа без firstName"""
        with allure.step("Отправить запрос на создание заказа без поля firstName"):
            response = requests.post(f"{BASE_URL}/orders", json=ORDER_WITHOUT_FIRST_NAME)
        
        with allure.step("Проверить статус код ответа (баг: ожидается 400)"):
            assert response.status_code == 201
        
        with allure.step("Проверить, что заказ создан и получен track"):
            response_json = response.json()
            assert "track" in response_json
            assert response_json["track"] > 0
    
    @allure.title("Создание заказа без lastName возвращает статус 201 (баг)")
    def test_create_order_without_last_name_status(self):
        """Проверка статуса при создании заказа без lastName"""
        with allure.step("Отправить запрос на создание заказа без поля lastName"):
            response = requests.post(f"{BASE_URL}/orders", json=ORDER_WITHOUT_LAST_NAME)
        
        with allure.step("Проверить статус код ответа (баг: ожидается 400)"):
            assert response.status_code == 201
        
        with allure.step("Проверить, что заказ создан и получен track"):
            response_json = response.json()
            assert "track" in response_json
            assert response_json["track"] > 0
    
    @allure.title("Создание заказа без address возвращает статус 201 (баг)")
    def test_create_order_without_address_status(self):
        """Проверка статуса при создании заказа без address"""
        with allure.step("Отправить запрос на создание заказа без поля address"):
            response = requests.post(f"{BASE_URL}/orders", json=ORDER_WITHOUT_ADDRESS)
        
        with allure.step("Проверить статус код ответа (баг: ожидается 400)"):
            assert response.status_code == 201
        
        with allure.step("Проверить, что заказ создан и получен track"):
            response_json = response.json()
            assert "track" in response_json
            assert response_json["track"] > 0

    @allure.title("Создание заказа без phone возвращает статус 201 (баг)")
    def test_create_order_without_phone_status(self):
        """Проверка статуса при создании заказа без phone"""
        with allure.step("Отправить запрос на создание заказа без поля phone"):
            response = requests.post(f"{BASE_URL}/orders", json=ORDER_WITHOUT_PHONE)
        
        with allure.step("Проверить статус код ответа (баг: ожидается 400)"):
            assert response.status_code == 201
        
        with allure.step("Проверить, что заказ создан и получен track"):
            response_json = response.json()
            assert "track" in response_json
            assert response_json["track"] > 0
    
    @allure.title("Создание заказа без rentTime возвращает статус 201 (баг)")
    def test_create_order_without_rent_time_status(self):
        """Проверка статуса при создании заказа без rentTime"""
        with allure.step("Отправить запрос на создание заказа без поля rentTime"):
            response = requests.post(f"{BASE_URL}/orders", json=ORDER_WITHOUT_RENT_TIME)
        
        with allure.step("Проверить статус код ответа (баг: ожидается 400)"):
            assert response.status_code == 201
        
        with allure.step("Проверить, что заказ создан и получен track"):
            response_json = response.json()
            assert "track" in response_json
            assert response_json["track"] > 0
    
    @allure.title("Создание заказа без deliveryDate возвращает статус 201 (баг)")
    def test_create_order_without_delivery_date_status(self):
        """Проверка статуса при создании заказа без deliveryDate"""
        with allure.step("Отправить запрос на создание заказа без поля deliveryDate"):
            response = requests.post(f"{BASE_URL}/orders", json=ORDER_WITHOUT_DELIVERY_DATE)
        
        with allure.step("Проверить статус код ответа (баг: ожидается 400)"):
            assert response.status_code == 201
        
        with allure.step("Проверить, что заказ создан и получен track"):
            response_json = response.json()
            assert "track" in response_json
            assert response_json["track"] > 0
 
    @allure.title("Создание заказа с минимальными обязательными полями возвращает статус 201")
    def test_create_minimal_order_status(self):
        """Проверка статуса при создании заказа с минимальными полями"""
        with allure.step("Отправить запрос на создание заказа с минимальными обязательными полями"):
            response = requests.post(f"{BASE_URL}/orders", json=MINIMAL_ORDER)
        
        with allure.step("Проверить статус код ответа"):
            assert response.status_code == 201
        
        with allure.step("Проверить, что заказ создан и получен track"):
            response_json = response.json()
            assert "track" in response_json
            assert response_json["track"] > 0
  
    @allure.title("Создание заказа только с именем возвращает статус 201 (баг)")
    def test_create_order_with_only_first_name_status(self):
        """Проверка статуса при создании заказа только с именем"""
        with allure.step("Отправить запрос на создание заказа только с полем firstName"):
            response = requests.post(f"{BASE_URL}/orders", json=EXTREME_MINIMAL_ORDER)
        
        with allure.step("Проверить статус код ответа (баг: ожидается 400)"):
            assert response.status_code == 201
        
        with allure.step("Проверить, что заказ создан и получен track"):
            response_json = response.json()
            assert "track" in response_json
            assert response_json["track"] > 0
    
    @allure.title("Создание заказа с пустым объектом возвращает статус 201 (баг)")
    def test_create_empty_order_status(self):
        """Проверка статуса при создании заказа с пустым объектом"""
        with allure.step("Отправить запрос на создание заказа с пустым объектом"):
            response = requests.post(f"{BASE_URL}/orders", json=EMPTY_ORDER)
        
        with allure.step("Проверить статус код ответа (баг: ожидается 400)"):
            assert response.status_code == 201
    
    @allure.title("Создание заказа возвращает поле track")
    def test_create_order_returns_track_field(self):
        """Проверка наличия поля track в ответе"""
        with allure.step("Отправить запрос на создание заказа"):
            response = requests.post(f"{BASE_URL}/orders", json=MINIMAL_ORDER)
        
        with allure.step("Проверить статус код ответа"):
            assert response.status_code == 201
        
        with allure.step("Проверить наличие поля track в ответе"):
            response_json = response.json()
            assert "track" in response_json
        
        with allure.step("Проверить, что track является положительным числом"):
            assert isinstance(response_json["track"], int)
            assert response_json["track"] > 0