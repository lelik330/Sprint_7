import allure

from methods.base_methods import BaseMethods
from urls import Urls


class CourierMethods:

    @staticmethod
    @allure.step("Создать курьера")
    def create_courier(body):
        return BaseMethods.post_data(Urls.CREATE_COURIER, body)

    @staticmethod
    @allure.step("Авторизоваться курьером")
    def login_courier(body):
        return BaseMethods.post_data(Urls.LOGIN_COURIER, body)

    @staticmethod
    @allure.step("Удалить курьера")
    def delete_courier(courier_id):
        return BaseMethods.delete(f"{Urls.DELETE_COURIER}/{courier_id}")

    @staticmethod
    @allure.step("Получить id курьера")
    def get_courier_id(login, password):
        response = CourierMethods.login_courier({
            "login": login,
            "password": password
        })
        return response.json()["id"]
