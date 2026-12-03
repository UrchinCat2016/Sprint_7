import allure
import requests

import urls
from config import BASE_URL, TIMEOUT


@allure.step("{method} {path}")
def _request(method, path, **kwargs):
    return requests.request(method, BASE_URL + path, timeout=TIMEOUT, **kwargs)


@allure.step("Создать курьера")
def create_courier(payload):
    return _request("POST", urls.COURIER, json=payload)


@allure.step("Авторизовать курьера")
def login_courier(payload):
    return _request("POST", urls.COURIER_LOGIN, json=payload)


@allure.step("Удалить курьера {courier_id}")
def delete_courier(courier_id):
    return _request("DELETE", urls.COURIER_BY_ID.format(courier_id=courier_id))


@allure.step("Создать заказ")
def create_order(payload):
    return _request("POST", urls.ORDERS, json=payload)


@allure.step("Отменить заказ {track}")
def cancel_order(track):
    return _request("PUT", urls.ORDER_CANCEL, params={"track": track})


@allure.step("Получить список заказов")
def get_orders(**params):
    return _request("GET", urls.ORDERS, params=params)
