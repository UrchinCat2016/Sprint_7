import allure
import pytest

from data import ORDER_COLORS
from helpers import make_order_data


@allure.feature("Создание заказа")
class TestCreateOrder:
    @allure.title("Создание заказа с цветами {colors} возвращает 201 и track")
    @pytest.mark.parametrize(
        "colors", ORDER_COLORS,
        ids=["black", "grey", "both", "no-color-field"],
    )
    def test_create_order_returns_track(self, order_factory, colors):
        response = order_factory(make_order_data(colors))

        assert response.status_code == 201
        track = response.json()["track"]
        assert type(track) is int
        assert track > 0
