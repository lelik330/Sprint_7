import allure

from methods.base_methods import BaseMethods
from urls import Urls


class OrderMethods:

    @staticmethod
    @allure.step("Создать заказ")
    def create_order(body):
        return BaseMethods.post_json(Urls.ORDERS, body)

    @staticmethod
    @allure.step("Получить список заказов")
    def get_orders_list():
        return BaseMethods.get(Urls.ORDERS)
