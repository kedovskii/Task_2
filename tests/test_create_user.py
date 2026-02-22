import allure
import time

from helpers.user_helper import generate_user_data
from constants import (
    STATUS_OK, STATUS_FORBIDDEN,
    MSG_USER_ALREADY_EXISTS, MSG_REQUIRED_FIELDS,
    LOGIN_RETRIES, LOGIN_RETRY_DELAY
)


@allure.feature("Создание пользователя")
class TestCreateUser:

    @allure.title("Создание уникального пользователя")
    def test_create_unique_user(self, user_api):
        user_data = generate_user_data()

        # Retry при rate limiting (сервер может вернуть 403)
        for _ in range(LOGIN_RETRIES):
            response = user_api.create_user(user_data)
            if response.status_code == STATUS_OK:
                break
            time.sleep(LOGIN_RETRY_DELAY)

        assert response.status_code == STATUS_OK
        assert response.json()["success"] is True

        # Удаляем созданного пользователя
        token = response.json().get("accessToken")
        if token:
            user_api.delete_user(token)

    @allure.title("Создание пользователя, который уже зарегистрирован")
    def test_create_duplicate_user(self, user_api, registered_user):
        user_data = registered_user["data"]

        response = user_api.create_user(user_data)

        assert response.status_code == STATUS_FORBIDDEN
        assert response.json()["success"] is False
        assert response.json()["message"] == MSG_USER_ALREADY_EXISTS

    @allure.title("Создание пользователя без email")
    def test_create_user_without_email(self, user_api):
        user_data = generate_user_data()
        del user_data["email"]

        response = user_api.create_user(user_data)

        # Удаляем пользователя, если он всё же был создан
        token = response.json().get("accessToken")
        if token:
            user_api.delete_user(token)

        assert response.status_code == STATUS_FORBIDDEN
        assert response.json()["success"] is False
        assert response.json()["message"] == MSG_REQUIRED_FIELDS

    @allure.title("Создание пользователя без пароля")
    def test_create_user_without_password(self, user_api):
        user_data = generate_user_data()
        del user_data["password"]

        response = user_api.create_user(user_data)

        # Удаляем пользователя, если он всё же был создан
        token = response.json().get("accessToken")
        if token:
            user_api.delete_user(token)

        assert response.status_code == STATUS_FORBIDDEN
        assert response.json()["success"] is False
        assert response.json()["message"] == MSG_REQUIRED_FIELDS

    @allure.title("Создание пользователя без имени")
    def test_create_user_without_name(self, user_api):
        user_data = generate_user_data()
        del user_data["name"]

        response = user_api.create_user(user_data)

        # Удаляем пользователя, если он всё же был создан
        token = response.json().get("accessToken")
        if token:
            user_api.delete_user(token)

        assert response.status_code == STATUS_FORBIDDEN
        assert response.json()["success"] is False
        assert response.json()["message"] == MSG_REQUIRED_FIELDS
