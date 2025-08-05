from helpers import generate_uniq_email, generate_name, generate_password

REGISTERED_USER = {
    'email': 'zdreev@yandex.ru',
    'password': '1234',
    'name': 'Zaur'
}
REGISTRATION_SET_WITHOUT_NAME = {
    'email': generate_uniq_email(),
    'password': generate_password()
}
REGISTRATION_SET_WITHOUT_EMAIL = {
    'password': generate_password(),
    'name': generate_name()
}
REGISTRATION_SET_WITHOUT_PASSWORD = {
    'email': generate_uniq_email(),
    'name': generate_name()
}
REGISTRATION_SET_OF_NEW_USER = {
    'email': generate_uniq_email(),
    'password': generate_password(),
    'name': generate_name()
}

CHANGE_NAME_WITHOUT_REGISTRATION = {
    'success': False,
    'message': 'You should be authorised'
}

SUCCESSFUL_USER_DELETING = {
    'success': True,
    'message': 'User successfully removed'
}

ORDER_WITHOUT_INGREDIENTS = {'success': False, 'message': 'Ingredient ids must be provided'}
ORDER_WITH_INCORRECT_INGREDIENT_ID = {'success': False, 'message': 'One or more ids provided are incorrect'}
