import pytest
import requests
import allure
from conftest import BASE_URL

class TestCourierCreation:
    
    @allure.title("Проверка успешного создания курьера")
    def test_create_courier_success(self, courier_data):
        response = requests.post(f"{BASE_URL}/courier", data=courier_data)
        
        assert response.status_code == 201
        assert response.json() == {"ok": True}
    
    @allure.title("Проверка невозможности создать двух одинаковых курьеров")
    def test_create_duplicate_courier_fails(self, registered_courier):
        if not registered_courier:
            pytest.skip("Не удалось создать первого курьера")
        
        duplicate_payload = {
            "login": registered_courier["login"],
            "password": registered_courier["password"],
            "firstName": registered_courier["firstName"]
        }
        
        response = requests.post(f"{BASE_URL}/courier", data=duplicate_payload)
        
        assert response.status_code == 409
        assert "Этот логин уже используется" in response.text
    
    @allure.title("Проверка создания курьера без обязательного поля")
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_create_courier_missing_required_field_fails(self, courier_data, missing_field):

        invalid_data = courier_data.copy()
        del invalid_data[missing_field]
        
        response = requests.post(f"{BASE_URL}/courier", data=invalid_data)
        
        assert response.status_code == 400
        assert "Недостаточно данных для создания учетной записи" in response.text
    
    @allure.title("Проверка создания курьера без поля firstName. Ожидание: курьер должен создаться успешно (код 201)")
    def test_create_courier_without_first_name_success(self, courier_data):

        courier_data_without_name = courier_data.copy()
        del courier_data_without_name["firstName"]
        
        response = requests.post(f"{BASE_URL}/courier", data=courier_data_without_name)
        
        assert response.status_code == 201
        assert response.json() == {"ok": True}
        
        # Проверяем, что созданный курьер может авторизоваться
        login_payload = {
            "login": courier_data_without_name["login"],
            "password": courier_data_without_name["password"]
        }
        login_response = requests.post(f"{BASE_URL}/courier/login", data=login_payload)
        assert login_response.status_code == 200
        assert "id" in login_response.json()
    
    @allure.title("Проверка создания курьера с существующим логином")
    def test_create_courier_with_existing_login_fails(self, registered_courier, courier_data):
        if not registered_courier:
            pytest.skip("Не удалось создать первого курьера")
        
        courier_data["login"] = registered_courier["login"]
        
        response = requests.post(f"{BASE_URL}/courier", data=courier_data)
        
        assert response.status_code == 409
        assert "Этот логин уже используется" in response.text
    
    @allure.title("Проверка создания курьера без пароля")
    def test_create_courier_without_password_fails(self, courier_data):
        courier_data.pop("password")
        response = requests.post(f"{BASE_URL}/courier", data=courier_data)
        
        assert response.status_code == 400
        assert "Недостаточно данных для создания учетной записи" in response.text
    
    @allure.title("Проверка создания курьера без логина")
    def test_create_courier_without_login_fails(self, courier_data):
        courier_data.pop("login")
        response = requests.post(f"{BASE_URL}/courier", data=courier_data)
        
        assert response.status_code == 400
        assert "Недостаточно данных для создания учетной записи" in response.text