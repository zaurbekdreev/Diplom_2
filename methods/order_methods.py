import requests
import allure
from service import stellarburgers


class OrderMethods:

    @classmethod
    @allure.step('Получаем все заказы')
    def get_orders_all(cls, access_token):
        response = requests.get(
            url=stellarburgers.orders_all,
            headers={'authorization': access_token}
        )
        return response.status_code, response.json()

    @classmethod
    @allure.step('Получаем заказы пользователя')
    def get_orders(cls, access_token):
        response = requests.get(
            url=stellarburgers.orders,
            headers={'authorization': access_token}
        )
        return response.status_code, response.json()

    @classmethod
    @allure.step('Создаем заказ')
    def post_orders(cls, access_token, data):
        response = requests.post(
            json=data,
            url=stellarburgers.orders,
            headers={'authorization': access_token}
        )
        return response.status_code, response.json()

    @classmethod
    @allure.step('Получаем список ингредиентов')
    def get_ingredients(cls):
        response = requests.get(
            url=stellarburgers.ingredients
        )
        return response.status_code, response.json()
