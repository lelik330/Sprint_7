import allure
import pytest

from data import CourierMessages, StatusCode
from helpers import generate_random_string
from methods.courier_methods import CourierMethods


@allure.feature("Логин курьера")
class TestLoginCourier:

    @allure.title("Курьер может авторизоваться")
    def test_login_courier_success(self, courier):
        response = CourierMethods.login_courier({
            "login": courier["login"],
            "password": courier["password"]
        })

        assert response.status_code == StatusCode.OK
        assert "id" in response.json()
        assert isinstance(response.json()["id"], int)

    @allure.title("Если при авторизации не передать login, возвращается ошибка")
    def test_login_courier_without_login_returns_error(self, courier):
        body = {
            "password": courier["password"]
        }

        response = CourierMethods.login_courier(body)

        assert response.status_code == StatusCode.BAD_REQUEST
        assert response.json()["message"] == CourierMessages.LOGIN_REQUIRED_FIELD


    @allure.title("Если при авторизации не передать password, возвращается ошибка")
    def test_login_courier_without_password_returns_error(self, courier):
        body = {
            "login": courier["login"]
        }

        response = CourierMethods.login_courier(body)

        assert response.status_code == StatusCode.BAD_REQUEST
        assert response.json()["mesage"] == CourierMessages.LOGIN_REQUIRED_FIELD

    @pytest.mark.parametrize("field, value", [
        ("login", "wrong_login"),
        ("password", "wrong_password")
    ])
    @allure.title("Система вернёт ошибку, если неправильно указать логин или пароль")
    def test_login_courier_with_wrong_login_or_password_returns_error(self, courier, field, value):
        body = {
            "login": courier["login"],
            "password": courier["password"]
        }
        body[field] = value

        response = CourierMethods.login_courier(body)

        assert response.status_code == StatusCode.NOT_FOUND
        assert response.json()["message"] == CourierMessages.LOGIN_NOT_FOUND

    @allure.title("Если авторизоваться под несуществующим пользователем, запрос возвращает ошибку")
    def test_login_nonexistent_courier_returns_error(self):
        response = CourierMethods.login_courier({
            "login": generate_random_string(10),
            "password": generate_random_string(10)
        })

        assert response.status_code == StatusCode.NOT_FOUND
        assert response.json()["message"] == CourierMessages.LOGIN_NOT_FOUND
