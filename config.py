BASE_URL = "https://qa-scooter.praktikum-services.ru/api/v1"

# Сообщения об ошибках из API
ERROR_MESSAGES = {
    "missing_data": "Недостаточно данных для создания учетной записи",
    "login_already_used": "Этот логин уже используется",
    "account_not_found": "Учетная запись не найдена",
    "insufficient_login_data": "Недостаточно данных для входа"
}

# Тестовые данные
TEST_COURIER = {
    "login": "test_courier",
    "password": "test123",
    "firstName": "Тест"
}

TEST_ORDER = {
    "firstName": "Иван",
    "lastName": "Петров",
    "address": "г. Москва, ул. Ленина, д. 10",
    "metroStation": 4,
    "phone": "+79991234567",
    "rentTime": 3,
    "deliveryDate": "2024-12-01",
    "comment": "Тестовый заказ"
}

# Обязательные поля для разных ручек
REQUIRED_FIELDS = {
    "courier_creation": ["login", "password"],  # firstName опционально!
    "courier_login": ["login", "password"]
}
