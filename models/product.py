from config import LOW_STOCK_LIMIT


class Product:
    """One product in the store."""

    def __init__(self, product_id, name, price, stock):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.stock = stock

    def to_dict(self):
        """Convert the object to a dictionary so it can be saved in JSON."""
        return vars(self).copy()

    @staticmethod
    def from_dict(data):
        """Create a Product object from a dictionary read from JSON."""
        return Product(**data)

    def is_low_stock(self):
        return self.stock < LOW_STOCK_LIMIT

    def __str__(self):
        warning = "  LOW STOCK" if self.is_low_stock() else ""
        return f"{self.product_id:<5}{self.name:<20}{self.price:>10.2f}{self.stock:>8}{warning}"
