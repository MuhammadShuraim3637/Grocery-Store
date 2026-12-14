from config import CUSTOMERS_FILE, PHONE_LENGTH
from models.customer import Customer
from utils.file_handler import load_data, save_data


class CustomerManager:
    """Keeps the list of customers and saves every change to the file."""

    def __init__(self):
        self.customers = [Customer.from_dict(item) for item in load_data(CUSTOMERS_FILE)]

    def save(self):
        save_data(CUSTOMERS_FILE, [customer.to_dict() for customer in self.customers])

    def next_id(self):
        """Biggest existing ID + 1 (or 1 if there are no customers)."""
        return max((c.customer_id for c in self.customers), default=0) + 1

    def find_by_id(self, customer_id):
        for customer in self.customers:
            if customer.customer_id == customer_id:
                return customer
        return None

    def find_by_phone(self, phone):
        for customer in self.customers:
            if customer.phone == phone:
                return customer
        return None

    def get_customer(self, customer_id):
        """Like find_by_id, but raises an error if the customer does not exist."""
        customer = self.find_by_id(customer_id)
        if customer is None:
            raise ValueError(f"No customer with ID {customer_id}.")
        return customer

    def check_phone(self, phone, current_customer=None):
        """Phone must be digits only, the right length, and not used by another customer."""
        if not phone.isdigit() or len(phone) != PHONE_LENGTH:
            raise ValueError(f"Phone must be exactly {PHONE_LENGTH} digits.")
        other = self.find_by_phone(phone)
        if other and other is not current_customer:
            raise ValueError(f"Phone {phone} is already used by {other.name}.")

    # ---------- CRUD ----------

    def add(self, name, phone):
        self.check_phone(phone)
        customer = Customer(self.next_id(), name, phone)
        self.customers.append(customer)
        self.save()
        return customer

    def update(self, customer_id, name=None, phone=None):
        """Change name and/or phone. An empty value is not changed."""
        customer = self.get_customer(customer_id)
        if phone:
            self.check_phone(phone, customer)
            customer.phone = phone
        if name:
            customer.name = name
        self.save()
        return customer

    def delete(self, customer_id):
        customer = self.get_customer(customer_id)
        self.customers.remove(customer)
        self.save()
        return customer

    def search(self, keyword):
        """Customers whose name or phone contains the keyword."""
        keyword = keyword.lower()
        return [c for c in self.customers if keyword in c.name.lower() or keyword in c.phone]
