from copy import deepcopy

import allure
import pytest

from data import OrderColors, OrderData, StatusCode
from methods.order_methods import OrderMethods


@allure.feature("Создание заказа")
class TestCreateOrder:

    @pytest.mark.parametrize("color", [
        OrderColors.BLACK,
        OrderColors.GREY,
        OrderColors.BLACK_AND_GREY,
        OrderColors.WITHOUT_COLOR
    ])
    @allure.title("Заказ можно создать с разными вариантами цвета")
    def test_create_order_with_different_color_options_returns_track(self, color):
        body = deepcopy(OrderData.DEFAULT_ORDER)
        body["color"] = color

        response = OrderMethods.create_order(body)

        assert response.status_code == StatusCode.CREATED
        assert "track" in response.json()
        assert isinstance(response.json()["track"], int)
