NEW = "Нове"
WAITING = "Очікує підтвердження"
CONFIRMED = "Підтверджено"
REJECTED = "Відхилено"
CANCELLED = "Скасовано"
DONE = "Завершено"

# з якого стану в який можна перейти, як на діаграмі станів
TRANSITIONS = {
    NEW: [WAITING, REJECTED],
    WAITING: [CONFIRMED, REJECTED, CANCELLED],
    CONFIRMED: [CANCELLED, DONE],
    REJECTED: [],
    CANCELLED: [],
    DONE: [],
}


class Booking:
    """Бронювання столика на певний час"""

    def __init__(self, id, guest, table, mailService, comment=""):
        self.id = id
        self.guest = guest
        self.table = table
        self.mailService = mailService
        self.comment = comment
        self.admin = None
        self.dateTime = None
        self.guestsCount = 0
        self.items = {}
        self.status = NEW

    def create(self, dateTime, guestsCount):
        if self.dateTime is not None:
            raise ValueError("Це бронювання вже створене")
        if not 1 <= guestsCount <= self.table.seats:
            raise ValueError(f"За столиком {self.table.seats} місць")
        free = self.table.isFree(dateTime)
        self.dateTime = dateTime
        self.guestsCount = guestsCount
        if free:
            self._change(WAITING)
            self.table.bookings.append(self)
        else:
            self._change(REJECTED)
        return free

    def addItem(self, item, quantity=1):
        if not item.isAvailable:
            raise ValueError(f"«{item.name}» зараз немає")
        if quantity < 1:
            raise ValueError("Кількість має бути більша за нуль")
        self.items[item] = self.items.get(item, 0) + quantity

    def total(self):
        return sum(item.price * quantity for item, quantity in self.items.items())

    def confirm(self):
        self._change(CONFIRMED)
        self.mailService.sendStatus(self)

    def reject(self):
        self._change(REJECTED)
        self.mailService.sendStatus(self)

    def cancel(self):
        self._change(CANCELLED)

    def complete(self):
        self._change(DONE)

    def isActive(self):
        return self.status in (WAITING, CONFIRMED)

    def _change(self, status):
        if status not in TRANSITIONS[self.status]:
            raise ValueError(f"Не можна перейти зі стану «{self.status}» у «{status}»")
        self.status = status
