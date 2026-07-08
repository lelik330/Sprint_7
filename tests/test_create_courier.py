import allure
import pytest

from data import CourierMessages, StatusCode
from helpers import generate_courier_body
from methods.courier_methods import CourierMethods


@allure.feature("Создание курьера")
class TestCreateCourier:

    @allure.title("Курьера можно создать")
    def test_create_courier_success(self):
        body = generate_courier_body()

        response = CourierMethods.create_courier(body)

        assert response.status_code == StatusCode.CREATED
        assert response.json() == {"ok": True}

        courier_id = CourierMethods.get_courier_id(body["login"], body["password"])
        CourierMethods.delete_courier(courier_id)

    @allure.title("Нельзя создать двух одинаковых курьеров")
    def test_create_two_identical_couriers_returns_error(self):
        body = generate_courier_body()
        CourierMethods.create_courier(body)

        response = CourierMethods.create_courier(body)

        assert response.status_code == StatusCode.CONFLICT
        assert response.json()["message"] == CourierMessages.DUPLICATE_LOGIN

        courier_id = CourierMethods.get_courier_id(body["login"], body["password"])
        CourierMethods.delete_courier(courier_id)

    @pytest.mark.parametrize("required_field", ["login", "password"])
    @allure.title("Чтобы создать курьера, нужно передать обязательные поля")
    def test_create_courier_without_required_field_returns_error(self, required_field):
        body = generate_courier_body()
        body.pop(required_field)

        response = CourierMethods.create_courier(body)

        assert response.status_code == StatusCode.BAD_REQUEST
        assert response.json()["message"] == CourierMessages.CREATE_REQUIRED_FIELD

    @allure.title("Если создать пользователя с логином, который уже есть, возвращается ошибка")
    def test_create_courier_with_existing_login_returns_error(self):
        body = generate_courier_body()
        CourierMethods.create_courier(body)

        body_with_existing_login = {
            "login": body["login"],
            "password": "new_password",
            "firstName": "new_first_name"
        }

        response = CourierMethods.create_courier(body_with_existing_login)

        assert response.status_code == StatusCode.CONFLICT
        assert response.json()["message"] == CourierMessages.DUPLICATE_LOGIN

        courier_id = CourierMethods.get_courier_id(body["login"], body["password"])
        CourierMethods.delete_courier(courier_id)
