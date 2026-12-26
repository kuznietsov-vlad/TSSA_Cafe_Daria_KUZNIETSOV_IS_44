import sqlite3
from pathlib import Path

SQL = Path(__file__).with_name("cafe_daria.sql")


def connect(path=":memory:"):
    """Створює базу з таблицями з cafe_daria.sql"""
    db = sqlite3.connect(path)
    # без цього SQLite не перевіряє зовнішні ключі
    db.execute("PRAGMA foreign_keys = ON")
    db.executescript(SQL.read_text(encoding="utf-8"))
    return db


def saveBooking(db, booking):
    """Зберігає бронювання разом з гостем, столиком і стравами"""
    guest, table, admin = booking.guest, booking.table, booking.admin
    with db:
        db.execute("INSERT OR IGNORE INTO Guest VALUES (?, ?, ?, ?)",
                   (guest.id, guest.name, guest.phone, guest.email or None))
        db.execute("INSERT OR IGNORE INTO DiningTable VALUES (?, ?, ?)",
                   (table.id, table.number, table.seats))
        if admin:
            db.execute("INSERT OR IGNORE INTO Admin VALUES (?, ?, ?, ?)",
                       (admin.id, admin.name, admin.login, admin.salt.hex() + ":" + admin.passwordHash))
        db.execute("INSERT INTO Booking VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                   (booking.id, guest.id, table.id, admin.id if admin else None,
                    booking.dateTime, booking.guestsCount, booking.comment, booking.status))
        for item, quantity in booking.items.items():
            db.execute("INSERT OR IGNORE INTO MenuItem VALUES (?, ?, ?, ?, ?)",
                       (item.id, item.name, item.category, item.price, item.isAvailable))
            db.execute("INSERT INTO BookingItem VALUES (?, ?, ?)", (booking.id, item.id, quantity))


def allBookings(db):
    return db.execute("""
        SELECT Booking.BookingId, Guest.Name, DiningTable.Number, Booking.DateTime, Booking.Status
        FROM Booking
        JOIN Guest ON Guest.GuestId = Booking.GuestId
        JOIN DiningTable ON DiningTable.TableId = Booking.TableId
        ORDER BY Booking.BookingId
    """).fetchall()
