import pytest
import allure
from data import REGISTERED_USER, REGISTRATION_SET_OF_NEW_USER
from methods.user_methods import UserMethods


class TestLogin:
    users = [
        (REGISTERED_USER, 200, True),
        (REGISTRATION_SET_OF_NEW_USER, 401, False)
    ]

    @pytest.mark.parametrize('user, status_code, success_status', users)
    @allure.title('Проверка логина пользователя')
    def test_login(self, user, status_code, success_status):
        code, body = UserMethods.post_sign_in(user)
        assert code == status_code and body['success'] is success_status
