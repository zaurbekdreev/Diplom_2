import faker
import time

fake = faker.Faker()


def generate_uniq_email():
    return f'{int(time.time() * 1000)}@yandex.ru'


def generate_name():
    return fake.first_name()


def generate_last_name():
    return fake.last_name()


def generate_password():
    return fake.password()
