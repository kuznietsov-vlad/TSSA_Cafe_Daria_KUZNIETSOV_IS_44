import hashlib
import hmac
import os

from Person import Person


class Admin(Person):
    """Адміністратор, розглядає бронювання і веде меню"""

    def __init__(self, id, name, login, password, email=""):
        super().__init__(id, name, email)
        self.login = login
        # сам пароль не зберігаємо, тільки хеш
        self.salt = os.urandom(16)
        self.passwordHash = self._hash(password)
        self.isSignedIn = False
        self.menu = {}

    def signIn(self, password):
        self.isSignedIn = hmac.compare_digest(self.passwordHash, self._hash(password))
        return self.isSignedIn

    def reviewBooking(self, booking, approve=True):
        self._check()
        if approve:
            booking.confirm()
        else:
            booking.reject()
        booking.admin = self

    def updateMenu(self, item):
        self._check()
        self.menu[item.id] = item

    def _check(self):
        if not self.isSignedIn:
            raise PermissionError("Спочатку треба увійти")

    def _hash(self, password):
        return hashlib.pbkdf2_hmac("sha256", password.encode(), self.salt, 100_000).hex()
