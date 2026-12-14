class Customer:
    """One customer of the store."""

    def __init__(self, customer_id, name, phone):
        self.customer_id = customer_id
        self.name = name
        self.phone = phone

    def to_dict(self):
        """Convert the object to a dictionary so it can be saved in JSON."""
        return vars(self).copy()

    @staticmethod
    def from_dict(data):
        """Create a Customer object from a dictionary read from JSON."""
        return Customer(**data)

    def __str__(self):
        return f"{self.customer_id:<5}{self.name:<20}{self.phone:<15}"
