"""Тести. Запуск: python -m unittest -v"""
import io
import sqlite3
import unittest
from contextlib import redirect_stdout

import Booking as b
from Admin import Admin
from Booking import Booking
from database import allBookings, connect, saveBooking
from Guest import Guest
from MailService import MailService
from MenuItem import MenuItem
from Review import Review
from Table import Table

TIME = "2027-01-10 18:00"


class CafeTest(unittest.TestCase):
    def setUp(self):
        self.table = Table(1, 5, 4)
        self.guest = Guest(1, "Оля", "+380501112233", "olia@example.com")
        self.admin = Admin(1, "Дарія", "daria", "demo-parol")
        self.admin.signIn("demo-parol")
        # щоб листи не заважали у виводі тестів
        output = redirect_stdout(io.StringIO())
        output.__enter__()
        self.addCleanup(output.__exit__, None, None, None)

    def book(self, id=1, time=TIME, count=2, guest=None):
        booking = Booking(id, guest or self.guest, self.table, MailService())
        booking.create(time, count)
        return booking

    def test_new_booking_waits(self):
        self.assertEqual(self.book().status, b.WAITING)

    def test_busy_table_is_rejected(self):
        self.book()
        self.assertEqual(self.book(2, "2027-01-10 19:00").status, b.REJECTED)

    def test_table_is_free_after_two_hours(self):
        self.book()
        self.assertTrue(self.table.isFree("2027-01-10 20:00"))

    def test_table_is_free_after_cancel(self):
        self.book().cancel()
        self.assertTrue(self.table.isFree(TIME))

    def test_too_many_guests(self):
        with self.assertRaises(ValueError):
            self.book(count=5)

    def test_confirm_sends_mail(self):
        booking = self.book()
        self.admin.reviewBooking(booking)
        self.assertEqual(booking.status, b.CONFIRMED)
        self.assertEqual(self.guest.mails, [b.CONFIRMED])

    def test_reject_sends_mail(self):
        self.admin.reviewBooking(self.book(), approve=False)
        self.assertEqual(self.guest.mails, [b.REJECTED])

    def test_no_mail_without_email(self):
        guest = Guest(2, "Іван", "+380671112233")
        self.admin.reviewBooking(self.book(guest=guest))
        self.assertEqual(guest.mails, [])

    def test_finished_booking_does_not_change(self):
        booking = self.book()
        booking.confirm()
        booking.complete()
        with self.assertRaises(ValueError):
            booking.cancel()

    def test_admin_must_sign_in(self):
        self.assertFalse(self.admin.signIn("123"))
        with self.assertRaises(PermissionError):
            self.admin.reviewBooking(self.book())

    def test_order_total(self):
        booking = self.book()
        booking.addItem(MenuItem(1, "Капучино", "Напої", 75), 2)
        self.assertEqual(booking.total(), 150)

    def test_wrong_price_and_rating(self):
        with self.assertRaises(ValueError):
            MenuItem(1, "Капучино", "Напої", -1)
        with self.assertRaises(ValueError):
            Review(1, self.guest, 6)

    def test_database(self):
        db = connect()
        self.addCleanup(db.close)
        booking = self.book()
        booking.addItem(MenuItem(1, "Капучино", "Напої", 75), 2)
        self.admin.reviewBooking(booking)
        saveBooking(db, booking)
        self.assertEqual(allBookings(db), [(1, "Оля", 5, TIME, b.CONFIRMED)])
        with self.assertRaises(sqlite3.IntegrityError):
            db.execute("INSERT INTO Booking (GuestId, TableId, DateTime, GuestsCount) VALUES (99, 1, 'x', 2)")


if __name__ == "__main__":
    unittest.main()
