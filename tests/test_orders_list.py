import allure

from data import StatusCode
from methods.order_methods import OrderMethods


@allure.feature("Список заказов")
class TestOrdersList:

    @allure.title("В тело ответа возвращается список заказов")
    def test_get_orders_list_returns_list_of_orders(self):
        response = OrderMethods.get_orders_list()

        assert response.status_code == StatusCode.OK
        assert "orders" in response.json()
        assert isinstance(response.json()["orders"], list)
