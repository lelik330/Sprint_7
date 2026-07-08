import pytest

from helpers import generate_courier_body
from methods.courier_methods import CourierMethods


@pytest.fixture
def courier():
    body = generate_courier_body()
    CourierMethods.create_courier(body)

    yield body

    courier_id = CourierMethods.get_courier_id(
        body["login"],
        body["password"]
    )
    CourierMethods.delete_courier(courier_id)
