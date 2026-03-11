import pytest
import requests
from helpers import (
    generate_courier_data, 
    create_courier, 
    delete_courier, 
    get_courier_id,
    get_first_order,
    create_and_login_courier
)

@pytest.fixture
def registered_courier():
    """
    Фикстура создаёт курьера и гарантированно удаляет его после теста.
    Возвращает данные курьера и его ID.
    """
    # Предусловие: создаём курьера
    courier_data, courier_id = create_and_login_courier()
    courier_info = {**courier_data, "id": courier_id}
    
    # Передаём данные в тест
    yield courier_info
    
    # Постусловие: удаляем курьера
    delete_courier(courier_id)
    
@pytest.fixture
def create_and_delete_courier():
    """
    Фикстура для создания курьера с автоматическим удалением.
    Возвращает функцию, которая создаёт курьера и запоминает его для удаления.
    """
    created_couriers = []
    
    def _create(courier_data=None):
        # Создаём курьера
        courier_data = generate_courier_data()
        
        courier_id = get_courier_id(courier_data["login"], courier_data["password"])
        created_couriers.append(courier_id)
        
        return {**courier_data, "id": courier_id}
    
    yield _create
    
    # Постусловие: удаляем всех созданных курьеров
    for courier_id in created_couriers:
        try:
            delete_courier(courier_id)
        except:
            pass  # Игнорируем ошибки при очистке