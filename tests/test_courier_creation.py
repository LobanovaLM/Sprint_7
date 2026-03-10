import allure
import pytest
import requests
import random
import string
from data import BASE_URL

class TestCourierCreation:
    
    @allure.title("Успешное создание курьера возвращает статус 201")
    def test_create_courier_status_code(self, generate_courier_data, create_courier, delete_courier):
        """Проверка только статус кода при создании"""
        data = generate_courier_data()
        
        response = requests.post(f"{BASE_URL}/courier", data=data)
        
        assert response.status_code == 201
        
        # Получаем ID для удаления - это обязательный шаг, не условие
        login_response = requests.post(
            f"{BASE_URL}/courier/login",
            data={"login": data["login"], "password": data["password"]}
        )
        assert login_response.status_code == 200, "Не удалось авторизоваться для получения ID"
        
        courier_id = login_response.json()["id"]
        delete_courier(courier_id)
    
    @allure.title("Успешное создание курьера возвращает ok=true")
    def test_create_courier_response_body(self, generate_courier_data, create_courier, delete_courier):
        """Проверка только тела ответа при создании"""
        data = generate_courier_data()
        
        response = requests.post(f"{BASE_URL}/courier", data=data)
        
        assert response.status_code == 201
        assert response.json() == {"ok": True}
        
        # Получаем ID для удаления
        login_response = requests.post(
            f"{BASE_URL}/courier/login",
            data={"login": data["login"], "password": data["password"]}
        )
        assert login_response.status_code == 200
        
        courier_id = login_response.json()["id"]
        delete_courier(courier_id)
    
    @allure.title("Создание курьера без логина возвращает 400")
    def test_create_courier_without_login_status(self, generate_courier_data):
        """Проверка статуса при создании без логина"""
        data = generate_courier_data()
        del data["login"]
        
        response = requests.post(f"{BASE_URL}/courier", data=data)
        
        assert response.status_code == 400
    
    @allure.title("Создание курьера без логина возвращает сообщение об ошибке")
    def test_create_courier_without_login_message(self, generate_courier_data):
        """Проверка сообщения при создании без логина"""
        data = generate_courier_data()
        del data["login"]
        
        response = requests.post(f"{BASE_URL}/courier", data=data)
        
        assert response.status_code == 400
        assert "Недостаточно данных для создания учетной записи" in response.text
    
    @allure.title("Создание курьера без пароля возвращает 400")
    def test_create_courier_without_password_status(self, generate_courier_data):
        """Проверка статуса при создании без пароля"""
        data = generate_courier_data()
        del data["password"]
        
        response = requests.post(f"{BASE_URL}/courier", data=data)
        
        assert response.status_code == 400
    
    @allure.title("Создание курьера без пароля возвращает сообщение об ошибке")
    def test_create_courier_without_password_message(self, generate_courier_data):
        """Проверка сообщения при создании без пароля"""
        data = generate_courier_data()
        del data["password"]
        
        response = requests.post(f"{BASE_URL}/courier", data=data)
        
        assert response.status_code == 400
        assert "Недостаточно данных для создания учетной записи" in response.text
    
    @allure.title("Создание курьера без имени возвращает 201")
    def test_create_courier_without_first_name_status(self, generate_courier_data, delete_courier):
        """Проверка статуса при создании без имени"""
        data = generate_courier_data()
        del data["firstName"]
        
        response = requests.post(f"{BASE_URL}/courier", data=data)
        
        assert response.status_code == 201
        
        # Получаем ID для удаления
        login_response = requests.post(
            f"{BASE_URL}/courier/login",
            data={"login": data["login"], "password": data["password"]}
        )
        assert login_response.status_code == 200
        
        courier_id = login_response.json()["id"]
        delete_courier(courier_id)
    
    @allure.title("Создание курьера без имени возвращает ok=true")
    def test_create_courier_without_first_name_body(self, generate_courier_data, delete_courier):
        """Проверка тела ответа при создании без имени"""
        data = generate_courier_data()
        del data["firstName"]
        
        response = requests.post(f"{BASE_URL}/courier", data=data)
        
        assert response.status_code == 201
        assert response.json() == {"ok": True}
        
        # Получаем ID для удаления
        login_response = requests.post(
            f"{BASE_URL}/courier/login",
            data={"login": data["login"], "password": data["password"]}
        )
        assert login_response.status_code == 200
        
        courier_id = login_response.json()["id"]
        delete_courier(courier_id)
    
    @allure.title("Создание дубликата курьера возвращает 409")
    def test_create_duplicate_courier_status(self, registered_courier, generate_courier_data):
        """Проверка статуса при создании дубликата"""
        data = generate_courier_data()
        data["login"] = registered_courier["login"]
        
        response = requests.post(f"{BASE_URL}/courier", data=data)
        
        assert response.status_code == 409
    
    @allure.title("Создание дубликата курьера возвращает сообщение об ошибке")
    def test_create_duplicate_courier_message(self, registered_courier, generate_courier_data):
        """Проверка сообщения при создании дубликата"""
        data = generate_courier_data()
        data["login"] = registered_courier["login"]
        
        response = requests.post(f"{BASE_URL}/courier", data=data)
        
        assert response.status_code == 409
        assert "Этот логин уже используется" in response.text