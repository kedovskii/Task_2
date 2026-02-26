import requests

from constants import BASE_URL, REQUEST_TIMEOUT, ORDERS_ENDPOINT, INGREDIENTS_ENDPOINT


class OrderAPI:
    """Методы для работы с эндпоинтами заказов."""

    def __init__(self):
        self.base_url = BASE_URL

    def create_order(self, order_data, token=None):
        """Создание заказа."""
        url = f"{self.base_url}{ORDERS_ENDPOINT}"
        headers = {}
        if token:
            headers["Authorization"] = token
        return requests.post(url, json=order_data, headers=headers, timeout=REQUEST_TIMEOUT)

    def get_user_orders(self, token=None):
        """Получение заказов пользователя."""
        url = f"{self.base_url}{ORDERS_ENDPOINT}"
        headers = {}
        if token:
            headers["Authorization"] = token
        return requests.get(url, headers=headers, timeout=REQUEST_TIMEOUT)

    def get_ingredients(self):
        """Получение списка ингредиентов."""
        url = f"{self.base_url}{INGREDIENTS_ENDPOINT}"
        return requests.get(url, timeout=REQUEST_TIMEOUT)
