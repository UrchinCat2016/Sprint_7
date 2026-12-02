import pytest

import api
from data import LOGIN_REQUIRED_FIELDS
from helpers import make_courier_data


@pytest.fixture
def courier_data():
    return make_courier_data()


@pytest.fixture
def courier_factory():
    created_credentials = []

    def create(payload):
        response = api.create_courier(payload)
        if response.status_code == 201:
            created_credentials.append(
                {field: payload.get(field) for field in LOGIN_REQUIRED_FIELDS}
            )
        return response

    yield create
    for credentials in created_credentials:
        response = api.login_courier(credentials)
        assert response.status_code == 200
        deleted = api.delete_courier(response.json()["id"])
        assert deleted.status_code == 200
        assert deleted.json() == {"ok": True}


@pytest.fixture
def registered_courier(courier_data, courier_factory):
    response = courier_factory(courier_data)
    assert response.status_code == 201
    assert response.json() == {"ok": True}
    return courier_data


@pytest.fixture
def courier_credentials(registered_courier):
    return {field: registered_courier[field] for field in LOGIN_REQUIRED_FIELDS}


@pytest.fixture
def order_factory():
    tracks = []

    def create(payload):
        response = api.create_order(payload)
        track = response.json().get("track")
        if track is not None:
            tracks.append(track)
        return response

    yield create
    for track in tracks:
        response = api.cancel_order(track)
        assert response.status_code == 200
        assert response.json() == {"ok": True}
