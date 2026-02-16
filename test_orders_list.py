import pytest
import requests
import allure
from conftest import BASE_URL

class TestOrdersList:
    
    @allure.title("Проверка получения списка заказов")
    def test_get_orders_list_success(self):
        response = requests.get(f"{BASE_URL}/orders")
        
        assert response.status_code == 200
        assert "orders" in response.json()
        assert isinstance(response.json()["orders"], list)
    
    @allure.title("Проверка структуры данных в списке заказов")
    def test_orders_list_structure(self):
        response = requests.get(f"{BASE_URL}/orders")
        
        assert response.status_code == 200
        orders = response.json()["orders"]
        
        # Проверяем структуру первого заказа, если список не пуст
        if orders:
            first_order = orders[0]
            expected_fields = ["id", "courierId", "firstName", "lastName", 
                              "address", "metroStation", "phone", "rentTime", 
                              "deliveryDate", "track", "status", "color", 
                              "comment", "createdAt", "updatedAt"]
            
            for field in expected_fields:
                assert field in first_order, f"Поле {field} отсутствует в заказе"
    
    @allure.title("Проверка получения списка заказов с ограничением")
    @pytest.mark.parametrize("limit", [1, 5, 10])
    def test_orders_list_with_limit(self, limit):
        response = requests.get(f"{BASE_URL}/orders", params={"limit": limit})
        
        assert response.status_code == 200
        orders = response.json()["orders"]
        assert len(orders) <= limit
    
    @allure.title("Проверка пагинации списка заказов")
    def test_orders_list_pagination(self):
        # Получаем первую страницу
        response_page1 = requests.get(f"{BASE_URL}/orders", params={"page": 0, "limit": 2})
        orders_page1 = response_page1.json()["orders"]
        
        # Получаем вторую страницу
        response_page2 = requests.get(f"{BASE_URL}/orders", params={"page": 1, "limit": 2})
        orders_page2 = response_page2.json()["orders"]
        
        # Проверяем, что страницы разные (если заказов достаточно)
        assert response_page1.status_code == 200
        assert response_page2.status_code == 200
        
        # Если есть заказы на обеих страницах, они должны быть разными
        if orders_page1 and orders_page2:
            assert orders_page1[0]["id"] != orders_page2[0]["id"]