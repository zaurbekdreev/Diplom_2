import pytest
import allure
from data import ORDER_WITHOUT_INGREDIENTS, ORDER_WITH_INCORRECT_INGREDIENT_ID
from methods.order_methods import OrderMethods


class TestOrders:

    @allure.title('Проверка получения списка всех заказов')
    def test_get_orders_all(self):
        code, body = OrderMethods.get_orders_all(None)
        assert code == 200 and body['success'] and body['orders']

    @pytest.mark.parametrize('expected_code, boolean', ((200, True), (401, False)))
    @allure.title('Проверка получения списка заказов для пользователей с токеном и без')
    def test_get_orders(self, create_user, boolean, expected_code):
        access_token = create_user['accessToken']
        code, body = OrderMethods.get_orders((None, access_token)[boolean])
        assert code == expected_code and body['success'] is boolean

    @allure.title('Проверка получения списка ингредиентов')
    def test_get_ingredients(self):
        code, body = OrderMethods.get_ingredients()
        assert code == 200 and body['success'] and body['data']

    @allure.title('Проверка создания непустого заказа авторизованным пользователем')
    def test_post_orders_with_ingredients(self, create_user, random_ingredient):
        access_token = create_user['accessToken']
        ingredient = random_ingredient['_id']
        code, body = OrderMethods.post_orders(access_token, {'ingredients': [ingredient]})
        assert code == 200 and body['success']

    @allure.title('Проверка создания пустого заказа авторизованным пользователем')
    def test_post_orders_without_ingredients(self, create_user):
        access_token = create_user['accessToken']
        code, body = OrderMethods.post_orders(access_token, {'ingredients': []})
        assert code == 400 and body == ORDER_WITHOUT_INGREDIENTS

    @allure.title('Проверка создания непустого заказа неавторизованным пользователем')
    def test_post_orders_without_token(self, create_user, random_ingredient):
        ingredient = random_ingredient['_id']
        code, body = OrderMethods.post_orders(None, {'ingredients': [ingredient]})
        assert code == 200 and body['success']

    @allure.title('Проверка создания непустого заказа авторизованным пользователем с некорректным id ингредиента')
    def test_post_orders_with_incorrect_hash_of_ingredient(self, create_user):
        access_token = create_user['accessToken']
        code, body = OrderMethods.post_orders(access_token, {'ingredients': ['61c0c5a71d1f82001bdaaa00']})
        assert code == 400 and body == ORDER_WITH_INCORRECT_INGREDIENT_ID
