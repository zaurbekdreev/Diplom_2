import allure
from data import SUCCESSFUL_USER_DELETING
from methods.user_methods import UserMethods


class TestDeleteUser:
    @allure.title('Проверка удаления пользователя')
    def test_delete_user(self, create_user):
        access_token = create_user['accessToken']
        code, body = UserMethods.delete_user(access_token)
        assert code == 202 and body == SUCCESSFUL_USER_DELETING
