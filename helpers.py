import requests
import random
import string
from data import BASE_URL

def generate_random_string(length):
    """Генерация случайной строки заданной длины"""
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for i in range(length))

def generate_courier_data():
    """Генерация данных для нового курьера"""
    return {
        "login": generate_random_string(10),
        "password": generate_random_string(10),
        "firstName": generate_random_string(10)
    }

def create_courier(courier_data):
    """Создание курьера и возврат ответа"""
    return requests.post(f"{BASE_URL}/courier", data=courier_data)

def login_courier(login, password):
    """Авторизация курьера"""
    return requests.post(
        f"{BASE_URL}/courier/login",
        data={"login": login, "password": password}
    )

def delete_courier(courier_id):
    """Удаление курьера по ID"""
    return requests.delete(f"{BASE_URL}/courier/{courier_id}")

def create_and_login_courier(courier_data=None):
    """Создание курьера и получение его ID"""
    if courier_data is None:
        courier_data = generate_courier_data()
    
    response = create_courier(courier_data)
    assert response.status_code == 201, f"Не удалось создать курьера: {response.text}"
    
    courier_id = get_courier_id(courier_data["login"], courier_data["password"])
    return courier_data, courier_id

# def register_new_courier_and_return_login_password(include_first_name=True):
#     """
#     Метод регистрации нового курьера возвращает список из логина и пароля
#     Параметр include_first_name определяет, нужно ли включать firstName
#     """
#     login_pass = []
    
#     login = generate_random_string(10)
#     password = generate_random_string(10)
    
#     payload = {
#         "login": login,
#         "password": password
#     }
    
#     if include_first_name:
#         first_name = generate_random_string(10)
#         payload["firstName"] = first_name
    
#     response = requests.post(f'{BASE_URL}/courier', data=payload)
    
#     if response.status_code == 201:
#         login_pass.append(login)
#         login_pass.append(password)
#         if include_first_name:
#             login_pass.append(first_name)
#         else:
#             login_pass.append(None)  # firstName отсутствует
    
#     return login_pass

def create_test_order(color=None):
    """Создание тестового заказа"""
    order_data = {
        "firstName": generate_random_string(8),
        "lastName": generate_random_string(8),
        "address": "г. Москва, ул. Тестовая, д. 1",
        "metroStation": random.randint(1, 10),
        "phone": f"+7{random.randint(1000000000, 9999999999)}",
        "rentTime": random.randint(1, 7),
        "deliveryDate": "2024-12-01",
        "comment": "Тестовый заказ"
    }
    
    if color is not None:
        order_data["color"] = color
    
    response = requests.post(f'{BASE_URL}/orders', json=order_data)
    
    if response.status_code == 201:
        return response.json()["track"]
    return None

def get_courier_id(login, password):
    """Получение ID курьера по логину и паролю"""
    login_payload = {
        "login": login,
        "password": password
    }
    response = requests.post(f'{BASE_URL}/courier/login', data=login_payload)
    
    if response.status_code == 200:
        return response.json()["id"]
    return None

def get_first_order():
    """Получение первого заказа из списка"""
    response = requests.get(f"{BASE_URL}/orders", params={"limit": 1})
    assert response.status_code == 200, "Не удалось получить список заказов"
    
    orders = response.json()["orders"]
    assert len(orders) > 0, "В системе нет ни одного заказа"
    
    return orders[0]