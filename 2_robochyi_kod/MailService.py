class MailService:
    """Надсилає листи про статус бронювання.
    Справжньої пошти немає, лист просто виводиться на екран."""

    def __init__(self, smtpHost="localhost"):
        self.smtpHost = smtpHost

    def sendStatus(self, booking):
        guest = booking.guest
        # без пошти лист не надсилаємо
        if not guest.email:
            return False
        print(f"  Лист на {guest.email}: бронювання №{booking.id}, статус «{booking.status}»")
        guest.receiveMail(booking.status)
        return True
