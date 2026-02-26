import requests

from constants import BASE_URL, REQUEST_TIMEOUT, REGISTER_ENDPOINT, LOGIN_ENDPOINT, USER_ENDPOINT


class UserAPI:
    """Методы для работы с эндпоинтами пользователя."""

    def __init__(self):
        self.base_url = BASE_URL

    def create_user(self, user_data):
        """Регистрация нового пользователя."""
        url = f"{self.base_url}{REGISTER_ENDPOINT}"
        return requests.post(url, json=user_data, timeout=REQUEST_TIMEOUT)

    def login_user(self, credentials):
        """Авторизация пользователя."""
        url = f"{self.base_url}{LOGIN_ENDPOINT}"
        return requests.post(url, json=credentials, timeout=REQUEST_TIMEOUT)

    def update_user(self, token, user_data):
        """Изменение данных пользователя (с авторизацией)."""
        url = f"{self.base_url}{USER_ENDPOINT}"
        headers = {"Authorization": token}
        return requests.patch(url, json=user_data, headers=headers, timeout=REQUEST_TIMEOUT)

    def update_user_no_auth(self, user_data):
        """Изменение данных пользователя (без авторизации)."""
        url = f"{self.base_url}{USER_ENDPOINT}"
        return requests.patch(url, json=user_data, timeout=REQUEST_TIMEOUT)

    def delete_user(self, token):
        """Удаление пользователя."""
        url = f"{self.base_url}{USER_ENDPOINT}"
        headers = {"Authorization": token}
        return requests.delete(url, headers=headers, timeout=REQUEST_TIMEOUT)
