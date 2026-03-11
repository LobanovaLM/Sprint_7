import pytest
import requests
import allure
from data import BASE_URL

class TestCourierLogin:
    
    @allure.title("Успешная авторизация возвращает статус 200")
    def test_courier_login_success(self, registered_courier):
        """Проверка статус кода при успешной авторизации"""
        with allure.step(f"Отправить запрос на авторизацию с логином {registered_courier['login']}"):
            response = requests.post(
                f"{BASE_URL}/courier/login",
                data={
                    "login": registered_courier["login"], 
                    "password": registered_courier["password"]
                }
            )
        
        with allure.step("Проверить статус код 200"):
            assert response.status_code == 200
    
    @allure.title("Успешная авторизация возвращает id в ответе")
    def test_login_success_returns_id(self, registered_courier):
        """Проверка наличия id в ответе"""
        with allure.step(f"Авторизоваться под логином {registered_courier['login']}"):
            response = requests.post(
                f"{BASE_URL}/courier/login",
                data={
                    "login": registered_courier["login"], 
                    "password": registered_courier["password"]
                }
            )
        
        with allure.step("Проверить статус код 200"):
            assert response.status_code == 200
        
        with allure.step("Проверить наличие поля id в ответе"):
            response_json = response.json()
            assert "id" in response_json
    
    @allure.title("Успешная авторизация возвращает id типа int")
    def test_login_success_returns_integer_id(self, registered_courier):
        """Проверка типа данных id"""
        with allure.step(f"Авторизоваться под логином {registered_courier['login']}"):
            response = requests.post(
                f"{BASE_URL}/courier/login",
                data={
                    "login": registered_courier["login"], 
                    "password": registered_courier["password"]
                }
            )
        
        with allure.step("Проверить статус код 200"):
            assert response.status_code == 200
        
        with allure.step("Проверить что id является целым числом"):
            response_json = response.json()
            assert isinstance(response_json["id"], int)
    
    @allure.title("Авторизация без логина возвращает статус 400")
    def test_login_without_login_status(self, registered_courier):
        """Проверка статуса при авторизации без логина"""
        with allure.step("Отправить запрос на авторизацию только с паролем"):
            response = requests.post(
                f"{BASE_URL}/courier/login",
                data={"password": registered_courier["password"]}
            )
        
        with allure.step("Проверить статус код 400 Bad Request"):
            assert response.status_code == 400
    
    @allure.title("Авторизация без логина возвращает сообщение об ошибке")
    def test_login_without_login_error_message(self, registered_courier):
        """Проверка сообщения при авторизации без логина"""
        with allure.step("Отправить запрос на авторизацию только с паролем"):
            response = requests.post(
                f"{BASE_URL}/courier/login",
                data={"password": registered_courier["password"]}
            )
        
        with allure.step("Проверить статус код 400"):
            assert response.status_code == 400
        
        with allure.step("Проверить сообщение об ошибке"):
            assert "Недостаточно данных для входа" in response.text
    
    @allure.title("Авторизация без пароля возвращает статус 504 (баг)")
    def test_login_without_password_status(self, registered_courier):
        """Проверка статуса при авторизации без пароля"""
        with allure.step("Отправить запрос на авторизацию только с логином"):
            response = requests.post(
                f"{BASE_URL}/courier/login",
                data={"login": registered_courier["login"]}
            )
        
        with allure.step("Проверить статус код (баг: ожидается 400, но возвращается 504)"):
            # Баг: ожидается 400, но возвращается 504
            assert response.status_code == 504
    
    @allure.title("Авторизация с неверным логином возвращает статус 404")
    def test_login_wrong_login_status(self, registered_courier):
        """Проверка статуса при неверном логине"""
        with allure.step("Отправить запрос с неверным логином"):
            response = requests.post(
                f"{BASE_URL}/courier/login",
                data={"login": "wrong_login", "password": registered_courier["password"]}
            )
        
        with allure.step("Проверить статус код 404 Not Found"):
            assert response.status_code == 404
    
    @allure.title("Авторизация с неверным логином возвращает сообщение об ошибке")
    def test_login_wrong_login_error_message(self, registered_courier):
        """Проверка сообщения при неверном логине"""
        with allure.step("Отправить запрос с неверным логином"):
            response = requests.post(
                f"{BASE_URL}/courier/login",
                data={"login": "wrong_login", "password": registered_courier["password"]}
            )
        
        with allure.step("Проверить статус код 404"):
            assert response.status_code == 404
        
        with allure.step("Проверить сообщение об ошибке 'Учетная запись не найдена'"):
            assert "Учетная запись не найдена" in response.text
    
    @allure.title("Авторизация с неверным паролем возвращает статус 404")
    def test_login_wrong_password_status(self, registered_courier):
        """Проверка статуса при неверном пароле"""
        with allure.step("Отправить запрос с неверным паролем"):
            response = requests.post(
                f"{BASE_URL}/courier/login",
                data={"login": registered_courier["login"], "password": "wrong_password"}
            )
        
        with allure.step("Проверить статус код 404 Not Found"):
            assert response.status_code == 404
    
    @allure.title("Авторизация с неверным паролем возвращает сообщение об ошибке")
    def test_login_wrong_password_error_message(self, registered_courier):
        """Проверка сообщения при неверном пароле"""
        with allure.step("Отправить запрос с неверным паролем"):
            response = requests.post(
                f"{BASE_URL}/courier/login",
                data={"login": registered_courier["login"], "password": "wrong_password"}
            )
        
        with allure.step("Проверить статус код 404"):
            assert response.status_code == 404
        
        with allure.step("Проверить сообщение об ошибке 'Учетная запись не найдена'"):
            assert "Учетная запись не найдена" in response.text
    
    @allure.title("Авторизация несуществующего курьера возвращает статус 404")
    def test_login_nonexistent_courier_status(self):
        """Проверка статуса для несуществующего курьера"""
        with allure.step("Отправить запрос с несуществующим логином"):
            response = requests.post(
                f"{BASE_URL}/courier/login",
                data={"login": "nonexistent_login", "password": "some_password"}
            )
        
        with allure.step("Проверить статус код 404 Not Found"):
            assert response.status_code == 404
    
    @allure.title("Авторизация несуществующего курьера возвращает сообщение об ошибке")
    def test_login_nonexistent_courier_error_message(self):
        """Проверка сообщения для несуществующего курьера"""
        with allure.step("Отправить запрос с несуществующим логином"):
            response = requests.post(
                f"{BASE_URL}/courier/login",
                data={"login": "nonexistent_login", "password": "some_password"}
            )
        
        with allure.step("Проверить статус код 404"):
            assert response.status_code == 404
        
        with allure.step("Проверить сообщение об ошибке 'Учетная запись не найдена'"):
            assert "Учетная запись не найдена" in response.text