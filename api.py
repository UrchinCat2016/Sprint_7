import allure
import requests

from config import BASE_URL, TIMEOUT


def _request(method, path, **kwargs):
    with allure.step(f"{method} {path}"):
        return requests.request(method, BASE_URL + path, timeout=TIMEOUT, **kwargs)


def create_courier(payload):
    return _request("POST", "/courier", json=payload)


def login_courier(payload):
    return _request("POST", "/courier/login", json=payload)


def delete_courier(courier_id):
    return _request("DELETE", f"/courier/{courier_id}")


def create_order(payload):
    return _request("POST", "/orders", json=payload)


def cancel_order(track):
    return _request("PUT", "/orders/cancel", params={"track": track})


def get_orders(**params):
    return _request("GET", "/orders", params=params)
