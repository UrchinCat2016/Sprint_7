import allure
import pytest

from data import (
    CREATE_MISSING_DATA,
    CREATE_REQUIRED_FIELDS,
    DUPLICATE_LOGIN,
    DUPLICATE_LOGIN_CASES,
    MISSING_FIELD_MODES,
)
from helpers import assert_error, unique_string, without_required_field


@allure.feature("Создание курьера")
class TestCreateCourier:
    @allure.title("Создание курьера возвращает 201 и ok=true")
    def test_create_courier_returns_ok(self, courier_data, courier_factory):
        response = courier_factory(courier_data)

        assert response.status_code == 201
        assert response.json() == {"ok": True}

    @allure.title("Повторный логин возвращает 409: changed_data={changed_data}")
    @pytest.mark.parametrize(
        "changed_data", DUPLICATE_LOGIN_CASES,
        ids=["same-courier", "same-login-other-data"],
    )
    def test_duplicate_login_returns_conflict(
        self, registered_courier, courier_factory, changed_data
    ):
        payload = registered_courier.copy()
        if changed_data:
            payload["password"] = unique_string()
            payload["firstName"] += "Other"
        response = courier_factory(payload)

        assert_error(response, 409, DUPLICATE_LOGIN)

    @allure.title("Создание без обязательного поля: {field}, {mode}")
    @pytest.mark.parametrize("field", CREATE_REQUIRED_FIELDS)
    @pytest.mark.parametrize("mode", MISSING_FIELD_MODES)
    def test_missing_required_field_returns_bad_request(
        self, courier_data, courier_factory, field, mode
    ):
        payload = without_required_field(courier_data, field, mode)
        response = courier_factory(payload)

        assert_error(response, 400, CREATE_MISSING_DATA)
