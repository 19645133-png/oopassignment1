class Product:
    _count = 0

    def __init__(self, name, sku, price, quantity):
        self.name = name
        self.sku = sku
        self.price = price
        self.quantity = quantity
        Product._count += 1

    @classmethod
    def count(cls):
        return cls._count
    @classmethod
    def from_csv_line(cls, line):
        name, sku, price, quantity = line.strip().split(",")
        return cls(name, sku, float(price), int(quantity))
    @staticmethod
    def is_valid_sku(sku):
        return (
            isinstance(sku, str)
            and len(sku) == 6
            and sku[:3].isalpha()
            and sku[3:].isdigit()
        )

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError("price must be a number")
        if value < 0:
            raise ValueError("price cannot be negative")
        self._price = value

    @property
    def quantity(self):
        return self._quantity

    @quantity.setter
    def quantity(self, value):
        if isinstance(value, bool) or not isinstance(value, int):
            raise TypeError("quantity must be an integer")
        if value < 0:
            raise ValueError("quantity cannot be negative")
        self._quantity = value
    @property
    def sku(self):
        return self._sku

    @sku.setter
    def sku(self, value):
        if not Product.is_valid_sku(value):
            raise ValueError("sku must be 3 letters followed by 3 digits")
        self._sku = value
    @property
    def line_value(self):
        return self.price * self.quantity

    @property
    def is_low_stock(self):
        return self.quantity < 5

    def __repr__(self):
        return f"Product({self.name!r}, {self.sku!r}, {self.price}, {self.quantity})"
