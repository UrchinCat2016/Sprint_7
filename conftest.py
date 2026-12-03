import allure
import pytest

import api
from helpers import get_courier_credentials, make_courier_data


@pytest.fixture
def courier_factory():
    created_credentials = []

    @allure.step("Создать курьера и запланировать очистку")
    def create(payload):
        response = api.create_courier(payload)
        if response.status_code == 201:
            created_credentials.append(get_courier_credentials(payload))
        return response

    yield create
    for credentials in created_credentials:
        response = api.login_courier(credentials)
        response.raise_for_status()
        api.delete_courier(response.json()["id"]).raise_for_status()


@pytest.fixture
def registered_courier(courier_factory):
    payload = make_courier_data()
    courier_factory(payload).raise_for_status()
    return payload


@pytest.fixture
def order_factory():
    tracks = []

    @allure.step("Создать заказ и запланировать отмену")
    def create(payload):
        response = api.create_order(payload)
        track = response.json().get("track")
        if track is not None:
            tracks.append(track)
        return response

    yield create
    for track in tracks:
        api.cancel_order(track).raise_for_status()
