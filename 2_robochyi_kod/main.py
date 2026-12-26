"""Показує бронювання від початку до кінця. Запуск: python main.py"""
import sqlite3

from Admin import Admin
from Booking import Booking
from database import allBookings, connect, saveBooking
from Guest import Guest
from MailService import MailService
from MenuItem import MenuItem
from Review import Review
from Table import Table

mail = MailService()
table = Table(1, 5, 4)
olia = Guest(1, "Оля", "+380501112233", "olia@example.com")
ivan = Guest(2, "Іван", "+380671112233")
# пароль тільки для прикладу
admin = Admin(1, "Дарія", "daria", "demo-parol")

print("1. Адміністратор входить і додає страви в меню")
print("  Неправильний пароль:", admin.signIn("123"))
print("  Правильний пароль:", admin.signIn("demo-parol"))
coffee = MenuItem(1, "Капучино", "Напої", 75)
cake = MenuItem(2, "Чізкейк", "Десерти", 120)
admin.updateMenu(coffee)
admin.updateMenu(cake)
print("  У меню:", ", ".join(item.name for item in admin.menu.values()))

print("2. Оля бронює столик і замовляє страви")
first = Booking(1, olia, table, mail, "біля вікна")
print("  Столик вільний:", first.create("2027-01-10 18:00", 2))
first.addItem(coffee, 2)
first.addItem(cake)
print(f"  Статус: {first.status}, замовлення на {first.total()} грн")

print("3. Адміністратор підтверджує, Олі йде лист")
admin.reviewBooking(first)
print("  Статус:", first.status)

print("4. Іван хоче той самий столик на 19:00")
second = Booking(2, ivan, table, mail)
print("  Столик вільний:", second.create("2027-01-10 19:00", 3))
print("  Статус:", second.status)

print("5. Іван бере інший час, але потім скасовує")
third = Booking(3, ivan, table, mail)
print("  Столик вільний:", third.create("2027-01-10 20:00", 3))
third.cancel()
print("  Статус:", third.status)

print("6. Оля прийшла і залишила відгук")
first.complete()
review = Review(1, olia, 5, "Дуже смачна кава")
review.publish()
print(f"  Статус: {first.status}, оцінка: {review.rating}")

print("7. Завершене бронювання скасувати не можна")
try:
    first.cancel()
except ValueError as error:
    print("  Помилка:", error)

print("8. Зберігаємо все в базу SQLite")
db = connect()
for booking in (first, second, third):
    saveBooking(db, booking)
for row in allBookings(db):
    print("  №{} {}, столик {}, {}, {}".format(*row))

print("9. База не приймає бронювання з гостем, якого немає")
try:
    db.execute("INSERT INTO Booking (GuestId, TableId, DateTime, GuestsCount) VALUES (99, 1, '2027-01-11 12:00', 2)")
except sqlite3.IntegrityError as error:
    print("  Помилка:", error)
