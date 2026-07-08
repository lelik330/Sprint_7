class StatusCode:
    OK = 200
    CREATED = 201
    BAD_REQUEST = 400
    NOT_FOUND = 404
    CONFLICT = 409
    GATEWAY_TIMEOUT = 504


class CourierMessages:
    DUPLICATE_LOGIN = "Этот логин уже используется. Попробуйте другой."
    CREATE_REQUIRED_FIELD = "Недостаточно данных для создания учетной записи"
    LOGIN_REQUIRED_FIELD = "Недостаточно данных для входа"
    LOGIN_NOT_FOUND = "Учетная запись не найдена"


class OrderData:
    DEFAULT_ORDER = {
        "firstName": "Dima",
        "lastName": "Samsonov",
        "address": "Moscow",
        "metroStation": 4,
        "phone": "+7 800 355 35 35",
        "rentTime": 5,
        "deliveryDate": "2026-07-11",
        "comment": "123"
    }


class OrderColors:
    BLACK = ["BLACK"]
    GREY = ["GREY"]
    BLACK_AND_GREY = ["BLACK", "GREY"]
    WITHOUT_COLOR = []
