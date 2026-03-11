import pytest
import requests
import allure
from data import BASE_URL

class TestOrdersList:

    @allure.title("Запрос списка заказов возвращает статус 200")
    def test_orders_list_status_code(self):
        """Проверка статус кода при получении списка заказов"""
        response = requests.get(f"{BASE_URL}/orders")
        assert response.status_code == 200

    @allure.title("Ответ содержит поле orders")
    def test_orders_list_has_orders_field(self):
        """Проверка наличия поля orders в ответе"""
        response = requests.get(f"{BASE_URL}/orders")
        assert response.status_code == 200
        response_json = response.json()
        assert "orders" in response_json
    
    @allure.title("Поле orders является списком")
    def test_orders_list_is_list(self):
        """Проверка типа поля orders"""
        response = requests.get(f"{BASE_URL}/orders")
        assert response.status_code == 200
        response_json = response.json()
        assert isinstance(response_json["orders"], list)
    
    @allure.title("Заказ содержит поле id")
    def test_order_has_id_field(self):
        """Проверка наличия поля id в заказе"""
        response = requests.get(f"{BASE_URL}/orders", params={"limit": 1})
        first_order = response.json()["orders"]
        assert "id" in first_order[0]
    
    @allure.title("Заказ содержит поле courierId")
    def test_order_has_courier_id_field(self):
        """Проверка наличия поля courierId в заказе"""
        response = requests.get(f"{BASE_URL}/orders", params={"limit": 1})
        first_order = response.json()["orders"]
        assert "courierId" in first_order[0]
    
    @allure.title("Заказ содержит поле firstName")
    def test_order_has_first_name_field(self):
        """Проверка наличия поля firstName в заказе"""
        response = requests.get(f"{BASE_URL}/orders", params={"limit": 1})
        first_order = response.json()["orders"]
        assert "firstName" in first_order[0]
    
    @allure.title("Заказ содержит поле lastName")
    def test_order_has_last_name_field(self):
        """Проверка наличия поля lastName в заказе"""
        response = requests.get(f"{BASE_URL}/orders", params={"limit": 1})
        first_order = response.json()["orders"]
        assert "lastName" in first_order[0]
    
    @allure.title("Заказ содержит поле address")
    def test_order_has_address_field(self):
        """Проверка наличия поля address в заказе"""
        response = requests.get(f"{BASE_URL}/orders", params={"limit": 1})
        first_order = response.json()["orders"]
        assert "address" in first_order[0]
    
    @allure.title("Заказ содержит поле metroStation")
    def test_order_has_metro_station_field(self):
        """Проверка наличия поля metroStation в заказе"""
        response = requests.get(f"{BASE_URL}/orders", params={"limit": 1})
        first_order = response.json()["orders"]
        assert "metroStation" in first_order[0]
    
    @allure.title("Заказ содержит поле phone")
    def test_order_has_phone_field(self):
        """Проверка наличия поля phone в заказе"""
        response = requests.get(f"{BASE_URL}/orders", params={"limit": 1})
        first_order = response.json()["orders"]
        assert "phone" in first_order[0]
    
    @allure.title("Заказ содержит поле rentTime")
    def test_order_has_rent_time_field(self):
        """Проверка наличия поля rentTime в заказе"""
        response = requests.get(f"{BASE_URL}/orders", params={"limit": 1})
        first_order = response.json()["orders"]
        assert "rentTime" in first_order[0]
    
    @allure.title("Заказ содержит поле deliveryDate")
    def test_order_has_delivery_date_field(self):
        """Проверка наличия поля deliveryDate в заказе"""
        response = requests.get(f"{BASE_URL}/orders", params={"limit": 1})
        first_order = response.json()["orders"]
        assert "deliveryDate" in first_order[0]
    
    @allure.title("Заказ содержит поле track")
    def test_order_has_track_field(self):
        """Проверка наличия поля track в заказе"""
        response = requests.get(f"{BASE_URL}/orders", params={"limit": 1})
        first_order = response.json()["orders"]
        assert "track" in first_order[0]
    
    @allure.title("Заказ содержит поле status")
    def test_order_has_status_field(self):
        """Проверка наличия поля status в заказе"""
        response = requests.get(f"{BASE_URL}/orders", params={"limit": 1})
        first_order = response.json()["orders"]
        assert "status" in first_order[0]
    
    @allure.title("Заказ содержит поле color")
    def test_order_has_color_field(self):
        """Проверка наличия поля color в заказе"""
        response = requests.get(f"{BASE_URL}/orders", params={"limit": 1})
        first_order = response.json()["orders"]
        assert "color" in first_order[0]
    
    @allure.title("Заказ содержит поле comment")
    def test_order_has_comment_field(self):
        """Проверка наличия поля comment в заказе"""
        response = requests.get(f"{BASE_URL}/orders", params={"limit": 1})
        first_order = response.json()["orders"]
        assert "comment" in first_order[0]
    
    @allure.title("Заказ содержит поле createdAt")
    def test_order_has_created_at_field(self):
        """Проверка наличия поля createdAt в заказе"""
        response = requests.get(f"{BASE_URL}/orders", params={"limit": 1})
        first_order = response.json()["orders"]
        assert "createdAt" in first_order[0]
    
    @allure.title("Заказ содержит поле updatedAt")
    def test_order_has_updated_at_field(self):
        """Проверка наличия поля updatedAt в заказе"""
        response = requests.get(f"{BASE_URL}/orders", params={"limit": 1})
        first_order = response.json()["orders"]
        assert "updatedAt" in first_order[0]
    
    @allure.title("Запрос с limit=1 возвращает не более 1 заказа")
    def test_orders_list_limit_1_count(self):
        """Проверка количества заказов при limit=1"""
        response = requests.get(f"{BASE_URL}/orders", params={"limit": 1})
        assert response.status_code == 200
        orders = response.json()["orders"]
        assert len(orders) <= 1

    @allure.title("Запрос с limit=5 возвращает не более 5 заказов")
    def test_orders_list_limit_5_count(self):
        """Проверка количества заказов при limit=5"""
        response = requests.get(f"{BASE_URL}/orders", params={"limit": 5})
        assert response.status_code == 200
        orders = response.json()["orders"]
        assert len(orders) <= 5

    @allure.title("Запрос с limit=10 возвращает не более 10 заказов")
    def test_orders_list_limit_10_count(self):
        """Проверка количества заказов при limit=10"""
        response = requests.get(f"{BASE_URL}/orders", params={"limit": 10})
        assert response.status_code == 200
        orders = response.json()["orders"]
        assert len(orders) <= 10

    @allure.title("Запрос страницы 0 возвращает статус 200")
    def test_orders_page_0_status(self):
        """Проверка статуса для страницы 0"""
        response = requests.get(f"{BASE_URL}/orders", params={"page": 0, "limit": 2})
        assert response.status_code == 200
    
    @allure.title("Запрос страницы 1 возвращает статус 200")
    def test_orders_page_1_status(self):
        """Проверка статуса для страницы 1"""
        response = requests.get(f"{BASE_URL}/orders", params={"page": 1, "limit": 2})
        assert response.status_code == 200
    
    @allure.title("Запрос с несуществующей страницей возвращает статус 200")
    def test_orders_invalid_page_status(self):
        """Проверка статуса для несуществующей страницы"""
        response = requests.get(f"{BASE_URL}/orders", params={"page": 9999, "limit": 2})
        assert response.status_code == 200