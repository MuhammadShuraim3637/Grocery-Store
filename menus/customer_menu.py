from utils.input_helper import get_text, get_name, get_phone, get_number, confirm, run_menu, show_error


class CustomerMenu:
    """Screens for Customer Management. Takes input and shows results;
    the real work is done by CustomerManager."""

    def __init__(self, manager):
        self.manager = manager

    def show(self):
        run_menu("Customer Management", {
            "1": ("Add Customer", self.add),
            "2": ("View All Customers", self.view_all),
            "3": ("Search Customer", self.search),
            "4": ("Update Customer", self.update),
            "5": ("Delete Customer", self.delete),
        })

    def print_table(self, customers, empty_message):
        if not customers:
            print(empty_message)
            return
        print(f"\n{'ID':<5}{'Name':<20}{'Phone':<15}")
        print("-" * 40)
        for customer in customers:
            print(customer)

    def ask_customer(self):
        """Ask for a customer ID and return the customer, or None if it does not exist."""
        customer_id = get_number("Customer ID: ", number_type=int, min_value=1)
        try:
            return self.manager.get_customer(customer_id)
        except ValueError as error:
            show_error(error)
            return None

    def add(self):
        name = get_name("Customer name: ", allow_digits=False)
        phone = get_phone("Phone: ")
        try:
            customer = self.manager.add(name, phone)
            print(f"Customer '{customer.name}' added with ID {customer.customer_id}.")
        except ValueError as error:
            show_error(error)

    def view_all(self):
        self.print_table(self.manager.customers, "No customers yet.")

    def search(self):
        keyword = get_text("Search name or phone: ")
        self.print_table(self.manager.search(keyword), f"No customer matches '{keyword}'.")

    def update(self):
        customer = self.ask_customer()
        if customer is None:
            return
        print(f"Current: {customer.name}, {customer.phone}  (press Enter to keep)")
        name = get_name("New name: ", allow_digits=False, allow_empty=True)
        phone = get_phone("New phone: ", allow_empty=True)
        if not name and not phone:
            print("Nothing changed.")
            return
        try:
            self.manager.update(customer.customer_id, name, phone)
            print("Customer updated.")
        except ValueError as error:
            show_error(error)

    def delete(self):
        customer = self.ask_customer()
        if customer and confirm(f"Delete '{customer.name}'?"):
            self.manager.delete(customer.customer_id)
            print("Customer deleted.")
