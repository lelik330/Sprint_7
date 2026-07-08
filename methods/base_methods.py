import allure
import requests


class BaseMethods:

    @staticmethod
    @allure.step("Отправить POST-запрос с form-data")
    def post_data(url, body):
        return requests.post(url, data=body)

    @staticmethod
    @allure.step("Отправить POST-запрос с JSON")
    def post_json(url, body):
        return requests.post(url, json=body)

    @staticmethod
    @allure.step("Отправить GET-запрос")
    def get(url):
        return requests.get(url)

    @staticmethod
    @allure.step("Отправить DELETE-запрос")
    def delete(url):
        return requests.delete(url)
