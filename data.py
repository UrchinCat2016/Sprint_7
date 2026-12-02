LOGIN_REQUIRED_FIELDS = ("login", "password")
CREATE_REQUIRED_FIELDS = (*LOGIN_REQUIRED_FIELDS, "firstName")
MISSING_FIELD_MODES = ("absent", "empty")
DUPLICATE_LOGIN_CASES = (False, True)
ORDER_COLORS = (["BLACK"], ["GREY"], ["BLACK", "GREY"], None)

CREATE_MISSING_DATA = "Недостаточно данных для создания учетной записи"
LOGIN_MISSING_DATA = "Недостаточно данных для входа"
ACCOUNT_NOT_FOUND = "Учетная запись не найдена"
DUPLICATE_LOGIN = "Этот логин уже используется. Попробуйте другой."

COURIER_FIRST_NAME = "Test"
ORDER_DATA = {
    "firstName": "Test",
    "lastName": "Order",
    "address": "Test street, 1",
    "metroStation": "4",
    "phone": "+7 000 000 00 00",
    "rentTime": 1,
    "comment": "Sprint_7 test order",
}
