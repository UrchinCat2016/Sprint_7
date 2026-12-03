import allure
import pytest

import api
from data import (
    ACCOUNT_NOT_FOUND,
    LOGIN_MISSING_DATA,
    LOGIN_REQUIRED_FIELDS,
    MISSING_FIELD_MODES,
)
from helpers import (
    assert_error,
    get_courier_credentials,
    make_courier_data,
    unique_string,
    without_required_field,
)


@allure.feature("Логин курьера")
class TestLoginCourier:
    @allure.title("Вход существующего курьера возвращает 200 и id")
    def test_login_returns_courier_id(self, registered_courier):
        response = api.login_courier(get_courier_credentials(registered_courier))

        assert response.status_code == 200
        courier_id = response.json()["id"]
        assert type(courier_id) is int
        assert courier_id > 0

    @allure.title("Вход без обязательного поля: {field}, {mode}")
    @pytest.mark.parametrize("field", LOGIN_REQUIRED_FIELDS)
    @pytest.mark.parametrize("mode", MISSING_FIELD_MODES)
    def test_missing_required_field_returns_bad_request(
        self, registered_courier, field, mode
    ):
        credentials = get_courier_credentials(registered_courier)
        payload = without_required_field(credentials, field, mode)
        response = api.login_courier(payload)

        assert_error(response, 400, LOGIN_MISSING_DATA)

    @allure.title("Неверное поле {field} возвращает 404")
    @pytest.mark.parametrize("field", LOGIN_REQUIRED_FIELDS)
    def test_wrong_credentials_return_not_found(
        self, registered_courier, field
    ):
        payload = get_courier_credentials(registered_courier)
        payload[field] = unique_string()
        response = api.login_courier(payload)

        assert_error(response, 404, ACCOUNT_NOT_FOUND)

    @allure.title("Вход незарегистрированного курьера возвращает 404")
    def test_unregistered_courier_returns_not_found(self):
        payload = get_courier_credentials(make_courier_data())
        response = api.login_courier(payload)

        assert_error(response, 404, ACCOUNT_NOT_FOUND)
