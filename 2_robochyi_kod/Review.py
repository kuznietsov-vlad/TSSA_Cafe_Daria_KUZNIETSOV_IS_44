from datetime import datetime


class Review:
    """Відгук гостя"""

    def __init__(self, id, guest, rating, text=""):
        if not 1 <= rating <= 5:
            raise ValueError("Оцінка має бути від 1 до 5")
        self.id = id
        self.guest = guest
        self.rating = rating
        self.text = text
        self.createdAt = None

    def publish(self):
        self.createdAt = datetime.now().strftime("%Y-%m-%d %H:%M")
