from config import STORE_NAME


class Sale:
    """One completed sale. Items are saved as plain text and numbers (not Product
    objects), so the record stays correct even if a product changes later."""

    def __init__(self, sale_id, date, customer, items, subtotal, discount_percent, discount, tax, total):
        self.sale_id = sale_id
        self.date = date                  # "YYYY-MM-DD HH:MM"
        self.customer = customer          # customer name, or "Walk-in"
        self.items = items                # list of {"name", "quantity", "price"}
        self.subtotal = subtotal
        self.discount_percent = discount_percent
        self.discount = discount
        self.tax = tax
        self.total = total

    def to_dict(self):
        """Convert the object to a dictionary so it can be saved in JSON."""
        return vars(self).copy()

    @staticmethod
    def from_dict(data):
        """Create a Sale object from a dictionary read from JSON."""
        return Sale(**data)

    def receipt_text(self):
        """Build the receipt as one string, line by line."""
        line = "-" * 40
        lines = [
            f"{STORE_NAME:^40}",
            f"{f'Receipt #{self.sale_id}':<20}{self.date:>20}",
            f"Customer: {self.customer}",
            line,
        ]
        for item in self.items:
            amount = item["price"] * item["quantity"]
            lines.append(f"{item['name']:<22}{'x' + str(item['quantity']):<6}{amount:>12.2f}")
        lines.append(line)
        lines.append(f"{'Subtotal':<28}{self.subtotal:>12.2f}")
        if self.discount > 0:
            lines.append(f"{f'Discount ({self.discount_percent:g}%)':<28}{-self.discount:>12.2f}")
        lines.append(f"{'Tax':<28}{self.tax:>12.2f}")
        lines.append(f"{'TOTAL':<28}{self.total:>12.2f}")
        lines.append(line)
        lines.append(f"{'Thank you for shopping!':^40}")
        return "\n".join(lines)

    def __str__(self):
        return f"{self.sale_id:<5}{self.date:<18}{self.customer:<20}{len(self.items):>6}{self.total:>12.2f}"
