from datetime import date, timedelta
from uuid import uuid4

from data import COURIER_FIRST_NAME, ORDER_DATA


def unique_string():
    return uuid4().hex


def make_courier_data():
    return {
        "login": "sprint7_" + unique_string(),
        "password": unique_string(),
        "firstName": COURIER_FIRST_NAME,
    }


def make_order_data(colors):
    payload = ORDER_DATA.copy()
    payload["deliveryDate"] = (date.today() + timedelta(days=1)).isoformat()
    if colors is not None:
        payload["color"] = list(colors)
    return payload


def without_required_field(payload, field, mode):
    result = payload.copy()
    if mode == "absent":
        result.pop(field)
    else:
        result[field] = ""
    return result


def assert_error(response, status, message):
    assert response.status_code == status
    assert response.json() == {"code": status, "message": message}
