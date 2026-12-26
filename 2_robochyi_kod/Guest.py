from Person import Person


class Guest(Person):
    """Гість, який бронює столик"""

    def __init__(self, id, name, phone, email=""):
        super().__init__(id, name, email)
        self.phone = phone
        self.mails = []

    def receiveMail(self, status):
        self.mails.append(status)
