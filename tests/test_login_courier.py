import allure
import pytest

import api
from data import (
    ACCOUNT_NOT_FOUND,
    LOGIN_MISSING_DATA,
    LOGIN_REQUIRED_FIELDS,
    MISSING_FIELD_MODES,
)
from helpers import assert_error, unique_string, without_required_field


@allure.feature("Логин курьера")
class TestLoginCourier:
    @allure.title("Вход существующего курьера возвращает 200 и id")
    def test_login_returns_courier_id(self, courier_credentials):
        response = api.login_courier(courier_credentials)

        assert response.status_code == 200
        courier_id = response.json()["id"]
        assert type(courier_id) is int
        assert courier_id > 0

    @allure.title("Вход без обязательного поля: {field}, {mode}")
    @pytest.mark.parametrize("field", LOGIN_REQUIRED_FIELDS)
    @pytest.mark.parametrize("mode", MISSING_FIELD_MODES)
    def test_missing_required_field_returns_bad_request(
        self, courier_credentials, field, mode
    ):
        payload = without_required_field(courier_credentials, field, mode)
        response = api.login_courier(payload)

        assert_error(response, 400, LOGIN_MISSING_DATA)

    @allure.title("Неверное поле {field} возвращает 404")
    @pytest.mark.parametrize("field", LOGIN_REQUIRED_FIELDS)
    def test_wrong_credentials_return_not_found(
        self, courier_credentials, field
    ):
        payload = courier_credentials.copy()
        payload[field] = unique_string()
        response = api.login_courier(payload)

        assert_error(response, 404, ACCOUNT_NOT_FOUND)

    @allure.title("Вход незарегистрированного курьера возвращает 404")
    def test_unregistered_courier_returns_not_found(self, courier_data):
        payload = {field: courier_data[field] for field in LOGIN_REQUIRED_FIELDS}
        response = api.login_courier(payload)

        assert_error(response, 404, ACCOUNT_NOT_FOUND)
