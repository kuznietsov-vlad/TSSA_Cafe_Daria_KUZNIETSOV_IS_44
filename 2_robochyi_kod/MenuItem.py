class MenuItem:
    """Страва або напій з меню"""

    def __init__(self, id, name, category, price, isAvailable=True):
        self.id = id
        self.name = name
        self.category = category
        self.isAvailable = isAvailable
        self.changePrice(price)

    def changePrice(self, price):
        if price < 0:
            raise ValueError("Ціна не може бути від'ємною")
        self.price = price
