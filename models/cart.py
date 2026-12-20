from config import TAX_RATE


class Cart:
    """Items a customer wants to buy, and the bill for them."""

    def __init__(self):
        # product_id -> {"product": Product object, "quantity": how many}
        self.items = {}
        self.discount_percent = 0

    def quantity_of(self, product_id):
        """How many of this product are already in the cart (0 if none)."""
        item = self.items.get(product_id)
        return item["quantity"] if item else 0

    def available(self, product):
        """How many more of this product can still be added (stock minus what is in the cart)."""
        return product.stock - self.quantity_of(product.product_id)

    def add_item(self, product, quantity):
        """Add a product. Adding the same product again increases its quantity."""
        available = self.available(product)
        if available == 0:
            raise ValueError(f"'{product.name}' is out of stock (or all of it is already in the cart).")
        if quantity > available:
            raise ValueError(f"Only {available} more '{product.name}' available.")
        new_quantity = self.quantity_of(product.product_id) + quantity
        self.items[product.product_id] = {"product": product, "quantity": new_quantity}

    def remove_item(self, product_id):
        if product_id not in self.items:
            raise ValueError("This product is not in the cart.")
        return self.items.pop(product_id)["product"]

    def is_empty(self):
        return len(self.items) == 0

    # ---------- Bill calculation ----------

    def subtotal(self):
        return sum(item["product"].price * item["quantity"] for item in self.items.values())

    def discount_amount(self):
        return self.subtotal() * self.discount_percent / 100

    def tax_amount(self):
        """Tax is charged on the price after discount."""
        return (self.subtotal() - self.discount_amount()) * TAX_RATE

    def total(self):
        return self.subtotal() - self.discount_amount() + self.tax_amount()
