import pytest
import allure
from random import choice
from methods.order_methods import OrderMethods
from methods.user_methods import UserMethods
from helpers import generate_uniq_email, generate_password, generate_name


@pytest.fixture
def create_user():
    with allure.step("Регистрация нового пользователя"):
        data = {
            'email': generate_uniq_email(),
            'password': generate_password(),
            'name': generate_name()
        }
        _, body = UserMethods.post_sign_up(data)
        yield body
        UserMethods.delete_user(body['accessToken'])


@pytest.fixture
def random_ingredient():
    with allure.step("Получение случайного ингредиента"):
        _, body = OrderMethods.get_ingredients()
        return choice(body['data'])
