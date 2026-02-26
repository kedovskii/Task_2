import allure

from constants import (
    STATUS_OK,
    STATUS_BAD_REQUEST,
    STATUS_INTERNAL_SERVER_ERROR,
    MSG_INGREDIENTS_REQUIRED
)


@allure.feature("Создание заказа")
class TestCreateOrder:

    @allure.title("Создание заказа с авторизацией и ингредиентами")
    def test_create_order_authorized_with_ingredients(self, order_api, registered_user, ingredients):
        token = registered_user["token"]
        order_data = {"ingredients": [ingredients[0]["_id"]]}

        response = order_api.create_order(order_data, token=token)

        assert response.status_code == STATUS_OK
        assert response.json()["success"] is True
        assert "order" in response.json()
        assert "number" in response.json()["order"]

    @allure.title("Создание заказа без авторизации с ингредиентами")
    def test_create_order_unauthorized_with_ingredients(self, order_api, ingredients):
        order_data = {"ingredients": [ingredients[0]["_id"]]}

        response = order_api.create_order(order_data)

        assert response.status_code == STATUS_OK
        assert response.json()["success"] is True

    @allure.title("Создание заказа без ингредиентов")
    def test_create_order_without_ingredients(self, order_api, registered_user):
        token = registered_user["token"]
        order_data = {"ingredients": []}

        response = order_api.create_order(order_data, token=token)

        assert response.status_code == STATUS_BAD_REQUEST
        assert response.json()["success"] is False
        assert response.json()["message"] == MSG_INGREDIENTS_REQUIRED

    @allure.title("Создание заказа с неверным хешем ингредиентов")
    def test_create_order_with_invalid_ingredient_hash(self, order_api, registered_user):
        token = registered_user["token"]
        order_data = {"ingredients": ["invalid_hash_123"]}

        response = order_api.create_order(order_data, token=token)

        assert response.status_code == STATUS_INTERNAL_SERVER_ERROR
