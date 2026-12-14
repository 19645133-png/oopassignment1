from product import Product


class Inventory:
    def __init__(self):
        self._products = {}
    @classmethod
    def from_lines(cls, lines):
        inventory = cls()
        for line in lines:
            inventory.add(Product.from_csv_line(line))
        return inventory

    def add(self, product):
        if not isinstance(product, Product):
            raise TypeError("only Product objects can be added")
        if product.sku in self._products:
            raise ValueError(f"SKU {product.sku} already exists")
        self._products[product.sku] = product

    def remove(self, sku):
        if sku not in self._products:
            raise KeyError(f"SKU {sku} not found")
        del self._products[sku]

    def find(self, sku):
        return self._products.get(sku)

    def total_value(self):
        return sum(p.line_value for p in self._products.values())
    def products(self):
        return list(self._products.values())

    def low_stock(self):
        return [p for p in self._products.values() if p.is_low_stock]
