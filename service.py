class Service:

    def __init__(self, url):
        self._base_url = url.rstrip('/')

    @property
    def main(self):
        return self._base_url

    @property
    def register(self):
        return f'{self.main}/api/auth/register'

    @property
    def login(self):
        return f'{self.main}/api/auth/login'

    @property
    def user(self):
        return f'{self.main}/api/auth/user'

    @property
    def orders_all(self):
        return f'{self.main}/api/orders/all'

    @property
    def orders(self):
        return f'{self.main}/api/orders'

    @property
    def ingredients(self):
        return f'{self.main}/api/ingredients'


stellarburgers = Service('https://stellarburgers.nomoreparties.site')
