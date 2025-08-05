import requests
import allure
from service import stellarburgers


class UserMethods:

    @classmethod
    @allure.step('Регистрируем пользователя')
    def post_sign_up(cls, data):
        response = requests.post(
            url=stellarburgers.register,
            json=data
        )
        return response.status_code, response.json()

    @classmethod
    @allure.step('Логиним пользователя')
    def post_sign_in(cls, data):
        response = requests.post(
            url=stellarburgers.login,
            json=data
        )
        return response.status_code, response.json()

    @classmethod
    @allure.step('Удаляем пользователя')
    def delete_user(cls, access_token):
        response = requests.delete(
            url=stellarburgers.user,
            headers={'authorization': access_token}
        )
        return response.status_code, response.json()

    @classmethod
    @allure.step('Получаем информацию по пользователю')
    def get_user(cls, access_token):
        response = requests.get(
            url=stellarburgers.user,
            headers={'authorization': access_token}
        )
        return response.status_code, response.json()

    @classmethod
    @allure.step('Обновляем информацию по пользователю')
    def patch_user(cls, data, access_token):
        response = requests.patch(
            json=data,
            url=stellarburgers.user,
            headers={'authorization': access_token}
        )
        return response.status_code, response.json()
