import pytest
import allure
from data import REGISTRATION_SET_OF_NEW_USER, REGISTERED_USER, REGISTRATION_SET_WITHOUT_PASSWORD, \
    REGISTRATION_SET_WITHOUT_NAME, REGISTRATION_SET_WITHOUT_EMAIL
from methods.user_methods import UserMethods


class TestRegistration:

    @allure.title('Проверка регистрации нового пользователя')
    def test_registration_of_new_user(self):
        code, body = UserMethods.post_sign_up(REGISTRATION_SET_OF_NEW_USER)
        assert code == 200 and body['success']

    cases = [
        REGISTRATION_SET_WITHOUT_NAME,
        REGISTRATION_SET_WITHOUT_EMAIL,
        REGISTRATION_SET_WITHOUT_PASSWORD
    ]

    @pytest.mark.parametrize('credentials', cases)
    @allure.title('Проверка регистрации нового пользователя без передачи обязательного поля')
    def test_registration_of_user_without_field(self, credentials):
        code, body = UserMethods.post_sign_up(credentials)
        assert code == 403 and not body['success']

    @allure.title('Проверка регистрации нового пользователя с зарегистрированным email')
    def test_registration_of_user_with_existing_email(self):
        code, body = UserMethods.post_sign_up(REGISTERED_USER)
        assert code == 403 and not body['success']
