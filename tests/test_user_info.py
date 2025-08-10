import allure
from data import CHANGE_NAME_WITHOUT_REGISTRATION
from helpers import generate_name, generate_uniq_email
from methods.user_methods import UserMethods


class TestUserInfo:

    @allure.title('Проверка получение данных о пользователе')
    def test_get_user(self, create_user):
        access_token = create_user['accessToken']
        code, body = UserMethods.get_user(access_token)
        assert code == 200 and body['success']

    @allure.title('Проверка изменения данных пользователя с передачей токена')
    def test_change_user_data_with_token(self, create_user):
        access_token = create_user['accessToken']
        expected_name, expected_email = generate_name(), generate_uniq_email()
        data = {'name': expected_name, 'email': expected_email}
        code, body = UserMethods.patch_user(data, access_token)
        actual_name, actual_email = body['user']['name'], body['user']['email']
        is_name_updated = actual_name == expected_name
        is_email_updated = actual_email == expected_email
        assert code == 200 and body['success'] and is_name_updated and is_email_updated

    @allure.title('Проверка изменения данных пользователя без передачи токена')
    def test_change_user_data_without_token(self, create_user):
        new_name, new_email = generate_name(), generate_uniq_email()
        data = {'name': new_name, 'email': new_email}
        code, body = UserMethods.patch_user(data, None)
        assert code == 401 and body == CHANGE_NAME_WITHOUT_REGISTRATION
