from datetime import datetime, timedelta

FORMAT = "%Y-%m-%d %H:%M"
# столик бронюється на дві години
DURATION = timedelta(hours=2)


class Table:
    """Столик у залі"""

    def __init__(self, id, number, seats):
        self.id = id
        self.number = number
        self.seats = seats
        self.bookings = []

    def isFree(self, dateTime):
        time = datetime.strptime(dateTime, FORMAT)
        for booking in self.bookings:
            if not booking.isActive():
                continue
            other = datetime.strptime(booking.dateTime, FORMAT)
            if abs(time - other) < DURATION:
                return False
        return True
