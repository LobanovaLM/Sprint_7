# Базовый URL API
BASE_URL = "https://qa-scooter.praktikum-services.ru/api/v1"


"""Тексты ответов"""
NOT_ENOUGH_DATA = "Недостаточно данных для создания учетной записи"
DOUBLE_LOGIN = "Этот логин уже используется"

"""Тестовые данные для заказов"""

# Базовый заказ со всеми полями
FULL_ORDER = {
    "firstName": "Иван",
    "lastName": "Петров",
    "address": "г. Москва, ул. Ленина, д. 10",
    "metroStation": 5,
    "phone": "+79991234567",
    "rentTime": 3,
    "deliveryDate": "2026-12-01",
    "comment": "Тестовый заказ"
}

# Минимальный заказ (только обязательные поля)
MINIMAL_ORDER = {
    "firstName": "Иван",
    "lastName": "Петров",
    "address": "г. Москва, ул. Ленина, д. 10",
    "phone": "+79991234567",
    "rentTime": 3,
    "deliveryDate": "2026-12-01"
}

# Экстремально минимальный заказ
EXTREME_MINIMAL_ORDER = {
    "firstName": "Иван"
}

# Пустой заказ
EMPTY_ORDER = {}

# Заказы с разными цветами
ORDER_WITH_BLACK = {
    "firstName": "Иван",
    "lastName": "Петров",
    "address": "г. Москва, ул. Ленина, д. 10",
    "metroStation": 5,
    "phone": "+79991234567",
    "rentTime": 3,
    "deliveryDate": "2026-12-01",
    "comment": "Тестовый заказ",
    "color": ["BLACK"]
}

ORDER_WITH_GREY = {
    "firstName": "Иван",
    "lastName": "Петров",
    "address": "г. Москва, ул. Ленина, д. 10",
    "metroStation": 5,
    "phone": "+79991234567",
    "rentTime": 3,
    "deliveryDate": "2026-12-01",
    "comment": "Тестовый заказ",
    "color": ["GREY"]
}

ORDER_WITH_BOTH_COLORS = {
    "firstName": "Иван",
    "lastName": "Петров",
    "address": "г. Москва, ул. Ленина, д. 10",
    "metroStation": 5,
    "phone": "+79991234567",
    "rentTime": 3,
    "deliveryDate": "2026-12-01",
    "comment": "Тестовый заказ",
    "color": ["BLACK", "GREY"]
}

ORDER_WITHOUT_COLOR = {
    "firstName": "Иван",
    "lastName": "Петров",
    "address": "г. Москва, ул. Ленина, д. 10",
    "metroStation": 5,
    "phone": "+79991234567",
    "rentTime": 3,
    "deliveryDate": "2026-12-01",
    "comment": "Тестовый заказ"
    # поле color отсутствует
}

# Заказы с отсутствующими полями
ORDER_WITHOUT_FIRST_NAME = {
    "lastName": "Петров",
    "address": "г. Москва, ул. Ленина, д. 10",
    "metroStation": 5,
    "phone": "+79991234567",
    "rentTime": 3,
    "deliveryDate": "2026-12-01",
    "comment": "Тестовый заказ",
    "color": ["BLACK"]
}

ORDER_WITHOUT_LAST_NAME = {
    "firstName": "Иван",
    "address": "г. Москва, ул. Ленина, д. 10",
    "metroStation": 5,
    "phone": "+79991234567",
    "rentTime": 3,
    "deliveryDate": "2026-12-01",
    "comment": "Тестовый заказ",
    "color": ["BLACK"]
}

ORDER_WITHOUT_ADDRESS = {
    "firstName": "Иван",
    "lastName": "Петров",
    "metroStation": 5,
    "phone": "+79991234567",
    "rentTime": 3,
    "deliveryDate": "2026-12-01",
    "comment": "Тестовый заказ",
    "color": ["BLACK"]
}

ORDER_WITHOUT_PHONE = {
    "firstName": "Иван",
    "lastName": "Петров",
    "address": "г. Москва, ул. Ленина, д. 10",
    "metroStation": 5,
    "rentTime": 3,
    "deliveryDate": "2026-12-01",
    "comment": "Тестовый заказ",
    "color": ["BLACK"]
}

ORDER_WITHOUT_RENT_TIME = {
    "firstName": "Иван",
    "lastName": "Петров",
    "address": "г. Москва, ул. Ленина, д. 10",
    "metroStation": 5,
    "phone": "+79991234567",
    "deliveryDate": "2026-12-01",
    "comment": "Тестовый заказ",
    "color": ["BLACK"]
}

ORDER_WITHOUT_DELIVERY_DATE = {
    "firstName": "Иван",
    "lastName": "Петров",
    "address": "г. Москва, ул. Ленина, д. 10",
    "metroStation": 5,
    "phone": "+79991234567",
    "rentTime": 3,
    "comment": "Тестовый заказ",
    "color": ["BLACK"]
}