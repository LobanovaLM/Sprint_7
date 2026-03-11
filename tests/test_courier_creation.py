import allure
import requests
from data import *
from helpers import (
    generate_courier_data,
    create_courier,
    login_courier,
    delete_courier,
    get_courier_id
)

class TestCourierCreation:
    
    @allure.title("Успешное создание курьера возвращает статус 201")
    def test_create_courier_status_code(self):
        """Проверка только статус кода при создании"""
        data = generate_courier_data()
        
        # Создаём курьера
        response = create_courier(data)
        
        assert response.status_code == 201
        assert response.json() == {"ok": True}
        
        courier_id = get_courier_id(data["login"], data["password"])
        delete_courier(courier_id)
    
    @allure.title("Создание курьера без логина возвращает 400")
    def test_create_courier_without_login_status(self):
        """Проверка статуса при создании без логина"""
        data = generate_courier_data()
        del data["login"]
        
        response = create_courier(data)
        
        assert response.status_code == 400
    
    @allure.title("Создание курьера без логина возвращает сообщение об ошибке")
    def test_create_courier_without_login_message(self):
        """Проверка сообщения при создании без логина"""
        data = generate_courier_data()
        del data["login"]
        
        response = create_courier(data)
        
        assert response.status_code == 400
        assert NOT_ENOUGH_DATA in response.text
    
    @allure.title("Создание курьера без пароля возвращает 400")
    def test_create_courier_without_password_status(self):
        """Проверка статуса при создании без пароля"""
        data = generate_courier_data()
        del data["password"]
        
        response = create_courier(data)
        
        assert response.status_code == 400
    
    @allure.title("Создание курьера без пароля возвращает сообщение об ошибке")
    def test_create_courier_without_password_message(self):
        """Проверка сообщения при создании без пароля"""
        data = generate_courier_data()
        del data["password"]
        
        response = create_courier(data)
        
        assert response.status_code == 400
        assert NOT_ENOUGH_DATA in response.text
    
    @allure.title("Создание курьера без имени возвращает 201")
    def test_create_courier_without_first_name_status(self):
        """Проверка статуса при создании без имени"""
        data = generate_courier_data()
        del data["firstName"]
        
        response = create_courier(data)
        
        assert response.status_code == 201
        
        courier_id = get_courier_id(data["login"], data["password"])
        delete_courier(courier_id)
    
    @allure.title("Создание курьера без имени возвращает ok=true")
    def test_create_courier_without_first_name_body(self):
        """Проверка тела ответа при создании без имени"""
        data = generate_courier_data()
        del data["firstName"]
        
        response = create_courier(data)
        
        assert response.status_code == 201
        assert response.json() == {"ok": True}
        
        courier_id = get_courier_id(data["login"], data["password"])
        delete_courier(courier_id)
    
    @allure.title("Создание дубликата курьера возвращает 409")
    def test_create_duplicate_courier_status(self, registered_courier):
        """Проверка статуса при создании дубликата"""
        data = generate_courier_data()
        data["login"] = registered_courier["login"]
        
        response = create_courier(data)
        
        assert response.status_code == 409
    
    @allure.title("Создание дубликата курьера возвращает сообщение об ошибке")
    def test_create_duplicate_courier_message(self, registered_courier):
        """Проверка сообщения при создании дубликата"""
        data = generate_courier_data()
        data["login"] = registered_courier["login"]
        
        response = create_courier(data)
        
        assert response.status_code == 409
        assert DOUBLE_LOGIN in response.text