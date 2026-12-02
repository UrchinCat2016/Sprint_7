import allure

import api


@allure.feature("Список заказов")
class TestGetOrders:
    @allure.title("Получение заказов возвращает 200 и список orders")
    def test_response_contains_orders_list(self):
        response = api.get_orders(limit=1, page=0)

        assert response.status_code == 200
        assert isinstance(response.json()["orders"], list)
