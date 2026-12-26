from abc import ABC


class Person(ABC):
    """Спільні дані гостя й адміністратора"""

    def __init__(self, id, name, email=""):
        self.id = id
        self.name = name
        self.email = email

    def getContacts(self):
        return f"{self.name}, {self.email or 'пошти немає'}"
