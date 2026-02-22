import allure

from faker import Faker
from constants import STATUS_OK, STATUS_UNAUTHORIZED, MSG_UNAUTHORIZED

fake = Faker()


@allure.feature("Изменение данных пользователя")
class TestUpdateUser:

    @allure.title("Изменение email с авторизацией")
    def test_update_email_authorized(self, user_api, registered_user):
        token = registered_user["token"]
        new_data = {"email": fake.email()}

        response = user_api.update_user(token, new_data)

        assert response.status_code == STATUS_OK
        assert response.json()["success"] is True
        assert response.json()["user"]["email"] == new_data["email"]

    @allure.title("Изменение имени с авторизацией")
    def test_update_name_authorized(self, user_api, registered_user):
        token = registered_user["token"]
        new_data = {"name": fake.first_name()}

        response = user_api.update_user(token, new_data)

        assert response.status_code == STATUS_OK
        assert response.json()["success"] is True
        assert response.json()["user"]["name"] == new_data["name"]

    @allure.title("Изменение пароля с авторизацией")
    def test_update_password_authorized(self, user_api, registered_user):
        token = registered_user["token"]
        new_data = {"password": fake.password(length=10)}

        response = user_api.update_user(token, new_data)

        assert response.status_code == STATUS_OK
        assert response.json()["success"] is True

    @allure.title("Изменение email без авторизации")
    def test_update_email_unauthorized(self, user_api):
        new_data = {"email": fake.email()}

        response = user_api.update_user_no_auth(new_data)

        assert response.status_code == STATUS_UNAUTHORIZED
        assert response.json()["success"] is False
        assert response.json()["message"] == MSG_UNAUTHORIZED

    @allure.title("Изменение имени без авторизации")
    def test_update_name_unauthorized(self, user_api):
        new_data = {"name": fake.first_name()}

        response = user_api.update_user_no_auth(new_data)

        assert response.status_code == STATUS_UNAUTHORIZED
        assert response.json()["success"] is False
        assert response.json()["message"] == MSG_UNAUTHORIZED

    @allure.title("Изменение пароля без авторизации")
    def test_update_password_unauthorized(self, user_api):
        new_data = {"password": fake.password(length=10)}

        response = user_api.update_user_no_auth(new_data)

        assert response.status_code == STATUS_UNAUTHORIZED
        assert response.json()["success"] is False
        assert response.json()["message"] == MSG_UNAUTHORIZED
