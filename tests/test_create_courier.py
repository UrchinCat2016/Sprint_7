import allure
import pytest

from data import (
    CREATE_MISSING_DATA,
    CREATE_REQUIRED_FIELDS,
    DUPLICATE_LOGIN,
    MISSING_FIELD_MODES,
)
from helpers import (
    assert_error,
    make_courier_data,
    unique_string,
    without_required_field,
)


@allure.feature("Создание курьера")
class TestCreateCourier:
    @allure.title("Создание курьера возвращает 201 и ok=true")
    def test_create_courier_returns_ok(self, courier_factory):
        response = courier_factory(make_courier_data())

        assert response.status_code == 201
        assert response.json() == {"ok": True}

    @allure.title("Повторное создание такого же курьера возвращает 409")
    def test_duplicate_courier_returns_conflict(
        self, registered_courier, courier_factory
    ):
        response = courier_factory(registered_courier)

        assert_error(response, 409, DUPLICATE_LOGIN)

    @allure.title("Существующий логин с другими данными возвращает 409")
    def test_existing_login_with_other_data_returns_conflict(
        self, registered_courier, courier_factory
    ):
        payload = registered_courier.copy()
        payload["password"] = unique_string()
        payload["firstName"] += "Other"
        response = courier_factory(payload)

        assert_error(response, 409, DUPLICATE_LOGIN)

    @allure.title("Создание без обязательного поля: {field}, {mode}")
    @pytest.mark.parametrize("field", CREATE_REQUIRED_FIELDS)
    @pytest.mark.parametrize("mode", MISSING_FIELD_MODES)
    def test_missing_required_field_returns_bad_request(
        self, courier_factory, field, mode
    ):
        payload = without_required_field(make_courier_data(), field, mode)
        response = courier_factory(payload)

        assert_error(response, 400, CREATE_MISSING_DATA)
