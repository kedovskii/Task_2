import time

import pytest

from api.user_api import UserAPI
from api.order_api import OrderAPI
from helpers.user_helper import generate_user_data
from constants import LOGIN_RETRIES, LOGIN_RETRY_DELAY


@pytest.fixture
def user_api():
    """Экземпляр UserAPI."""
    return UserAPI()


@pytest.fixture
def order_api():
    """Экземпляр OrderAPI."""
    return OrderAPI()


def _register_with_retry(user_api, user_data):
    """Регистрация с повторными попытками.

    Сервер может возвращать 403 при высокой частоте запросов.
    Retry с паузой позволяет дождаться снятия ограничения.
    """
    for _ in range(LOGIN_RETRIES):
        response = user_api.create_user(user_data)
        if response.status_code == 200:
            return response
        time.sleep(LOGIN_RETRY_DELAY)
    return response


def _login_with_retry(user_api, email, password):
    """Логин с повторными попытками при 401.

    Сервер после регистрации не всегда сразу «видит» нового пользователя,
    что приводит к 401-ошибкам.
    Retry позволяет дождаться, пока данные станут доступны.
    """
    credentials = {"email": email, "password": password}
    for _ in range(LOGIN_RETRIES):
        response = user_api.login_user(credentials)
        if response.status_code == 200:
            return response.json().get("accessToken")
        time.sleep(LOGIN_RETRY_DELAY)
    return None


@pytest.fixture
def registered_user(user_api):
    """Создание пользователя перед тестом и удаление после."""
    user_data = generate_user_data()
    response = _register_with_retry(user_api, user_data)
    token = None
    if response.status_code == 200:
        token = response.json().get("accessToken")

        # Получаем свежий токен через логин с retry
        fresh_token = _login_with_retry(
            user_api, user_data["email"], user_data["password"]
        )
        if fresh_token:
            token = fresh_token

    yield {"data": user_data, "token": token, "response": response}

    # Удаление пользователя после теста
    if token:
        user_api.delete_user(token)


@pytest.fixture
def ingredients(order_api):
    """Получение списка ингредиентов из API."""
    response = order_api.get_ingredients()
    return response.json()["data"]


@pytest.fixture
def user_cleanup(user_api):
    tokens_to_delete = []
    def register_token(response):
        """Регистрирует токен из ответа для последующего удаления."""
        if response and response.status_code == 200:
            token = response.json().get("accessToken")
            if token:
                tokens_to_delete.append(token)
        return response

    yield register_token

    # Cleanup: удаляем всех созданных пользователей
    for token in tokens_to_delete:
        user_api.delete_user(token)
