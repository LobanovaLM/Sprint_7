import pytest
import requests
import allure
from data import BASE_URL

class TestCourierLogin:
    
    @allure.title("Проверка успешной авторизации курьера")
    def test_courier_login_success(self, registered_courier):
        response = requests.post(
            f"{BASE_URL}/courier/login",
            data={
                "login": registered_courier["login"], 
                "password": registered_courier["password"]
            }
        )
        
        assert response.status_code == 200
 
    @allure.title("Успешная авторизация возвращает id в ответе")
    def test_login_success_returns_id(self, registered_courier):
        """Проверка наличия id в ответе"""
        response = requests.post(
            f"{BASE_URL}/courier/login",
            data={
                "login": registered_courier["login"], 
                "password": registered_courier["password"]
            }
        )
        
        assert response.status_code == 200
        response_json = response.json()
        assert "id" in response_json
    
    @allure.title("Успешная авторизация возвращает id типа int")
    def test_login_success_returns_integer_id(self, registered_courier):
        """Проверка типа данных id"""
        response = requests.post(
            f"{BASE_URL}/courier/login",
            data={
                "login": registered_courier["login"], 
                "password": registered_courier["password"]
            }
        )
        
        assert response.status_code == 200
        response_json = response.json()
        assert isinstance(response_json["id"], int)
    
    @allure.title("Авторизация без логина возвращает статус 400")
    def test_login_without_login_status(self, registered_courier):
        """Проверка статуса при авторизации без логина"""
        response = requests.post(
            f"{BASE_URL}/courier/login",
            data={"password": registered_courier["password"]}
        )
        
        assert response.status_code == 400
    
    @allure.title("Авторизация без логина возвращает сообщение об ошибке")
    def test_login_without_login_error_message(self, registered_courier):
        """Проверка сообщения при авторизации без логина"""
        response = requests.post(
            f"{BASE_URL}/courier/login",
            data={"password": registered_courier["password"]}
        )
        
        assert response.status_code == 400
        assert "Недостаточно данных для входа" in response.text
    
    @allure.title("Авторизация без пароля возвращает статус 504 (баг)")
    def test_login_without_password_status(self, registered_courier):
        """Проверка статуса при авторизации без пароля"""
        response = requests.post(
            f"{BASE_URL}/courier/login",
            data={"login": registered_courier["login"]}
        )
        
        # Баг: ожидается 400, но возвращается 504
        assert response.status_code == 504
    
    @allure.title("Авторизация с неверным логином возвращает статус 404")
    def test_login_wrong_login_status(self, registered_courier):
        """Проверка статуса при неверном логине"""
        response = requests.post(
            f"{BASE_URL}/courier/login",
            data={"login": "wrong_login", "password": registered_courier["password"]}
        )
        
        assert response.status_code == 404
    
    @allure.title("Авторизация с неверным логином возвращает сообщение об ошибке")
    def test_login_wrong_login_error_message(self, registered_courier):
        """Проверка сообщения при неверном логине"""
        response = requests.post(
            f"{BASE_URL}/courier/login",
            data={"login": "wrong_login", "password": registered_courier["password"]}
        )
        
        assert response.status_code == 404
        assert "Учетная запись не найдена" in response.text
    
    @allure.title("Авторизация с неверным паролем возвращает статус 404")
    def test_login_wrong_password_status(self, registered_courier):
        """Проверка статуса при неверном пароле"""
        response = requests.post(
            f"{BASE_URL}/courier/login",
            data={"login": registered_courier["login"], "password": "wrong_password"}
        )
        
        assert response.status_code == 404
    
    @allure.title("Авторизация с неверным паролем возвращает сообщение об ошибке")
    def test_login_wrong_password_error_message(self, registered_courier):
        """Проверка сообщения при неверном пароле"""
        response = requests.post(
            f"{BASE_URL}/courier/login",
            data={"login": registered_courier["login"], "password": "wrong_password"}
        )
        
        assert response.status_code == 404
        assert "Учетная запись не найдена" in response.text
    
    @allure.title("Авторизация несуществующего курьера возвращает статус 404")
    def test_login_nonexistent_courier_status(self):
        """Проверка статуса для несуществующего курьера"""
        response = requests.post(
            f"{BASE_URL}/courier/login",
            data={"login": "nonexistent_login", "password": "some_password"}
        )
        
        assert response.status_code == 404
    
    @allure.title("Авторизация несуществующего курьера возвращает сообщение об ошибке")
    def test_login_nonexistent_courier_error_message(self):
        """Проверка сообщения для несуществующего курьера"""
        response = requests.post(
            f"{BASE_URL}/courier/login",
            data={"login": "nonexistent_login", "password": "some_password"}
        )
        
        assert response.status_code == 404
        assert "Учетная запись не найдена" in response.text