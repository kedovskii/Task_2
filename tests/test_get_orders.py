import allure

from constants import STATUS_OK, STATUS_UNAUTHORIZED, MSG_UNAUTHORIZED


@allure.feature("Получение заказов пользователя")
class TestGetOrders:

    @allure.title("Получение заказов авторизованного пользователя")
    def test_get_orders_authorized(self, order_api, registered_user):
        token = registered_user["token"]

        response = order_api.get_user_orders(token=token)

        assert response.status_code == STATUS_OK
        assert response.json()["success"] is True
        assert "orders" in response.json()

    @allure.title("Получение заказов без авторизации")
    def test_get_orders_unauthorized(self, order_api):
        response = order_api.get_user_orders()

        assert response.status_code == STATUS_UNAUTHORIZED
        assert response.json()["success"] is False
        assert response.json()["message"] == MSG_UNAUTHORIZED
