import allure

from helpers.user_helper import generate_login_data
from constants import STATUS_OK, STATUS_UNAUTHORIZED, MSG_INVALID_CREDENTIALS


@allure.feature("Логин пользователя")
class TestLoginUser:

    @allure.title("Логин под существующим пользователем")
    def test_login_existing_user(self, user_api, registered_user):
        credentials = generate_login_data(
            registered_user["data"]["email"],
            registered_user["data"]["password"]
        )

        response = user_api.login_user(credentials)

        assert response.status_code == STATUS_OK
        assert response.json()["success"] is True
        assert "accessToken" in response.json()
        assert "refreshToken" in response.json()

    @allure.title("Логин с неверным email")
    def test_login_wrong_email(self, user_api, registered_user):
        credentials = generate_login_data(
            "wrong_" + registered_user["data"]["email"],
            registered_user["data"]["password"]
        )

        response = user_api.login_user(credentials)

        assert response.status_code == STATUS_UNAUTHORIZED
        assert response.json()["success"] is False
        assert response.json()["message"] == MSG_INVALID_CREDENTIALS

    @allure.title("Логин с неверным паролем")
    def test_login_wrong_password(self, user_api, registered_user):
        credentials = generate_login_data(
            registered_user["data"]["email"],
            "wrong_password"
        )

        response = user_api.login_user(credentials)

        assert response.status_code == STATUS_UNAUTHORIZED
        assert response.json()["success"] is False
        assert response.json()["message"] == MSG_INVALID_CREDENTIALS
