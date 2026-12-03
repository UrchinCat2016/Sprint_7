from datetime import date, timedelta
from uuid import uuid4

import allure

from data import COURIER_FIRST_NAME, LOGIN_REQUIRED_FIELDS, ORDER_DATA


@allure.step("Сгенерировать уникальную строку")
def unique_string():
    return uuid4().hex


@allure.step("Подготовить данные нового курьера")
def make_courier_data():
    return {
        "login": "sprint7_" + unique_string(),
        "password": unique_string(),
        "firstName": COURIER_FIRST_NAME,
    }


@allure.step("Подготовить данные для входа курьера")
def get_courier_credentials(payload):
    return {field: payload.get(field) for field in LOGIN_REQUIRED_FIELDS}


@allure.step("Подготовить заказ с цветами {colors}")
def make_order_data(colors):
    payload = ORDER_DATA.copy()
    payload["deliveryDate"] = (date.today() + timedelta(days=1)).isoformat()
    if colors is not None:
        payload["color"] = list(colors)
    return payload


@allure.step("Подготовить обязательное поле {field}: {mode}")
def without_required_field(payload, field, mode):
    result = payload.copy()
    if mode == "absent":
        result.pop(field)
    else:
        result[field] = ""
    return result


@allure.step("Проверить ошибку {status}")
def assert_error(response, status, message):
    assert response.status_code == status
    assert response.json() == {"code": status, "message": message}
