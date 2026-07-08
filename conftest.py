import pytest

from helpers import register_new_courier_and_return_login_password
from methods.courier_methods import CourierMethods


@pytest.fixture
def courier():
    login, password, first_name = register_new_courier_and_return_login_password()

    yield {
        "login": login,
        "password": password,
        "firstName": first_name
    }

    courier_id = CourierMethods.get_courier_id(login, password)
    CourierMethods.delete_courier(courier_id)
