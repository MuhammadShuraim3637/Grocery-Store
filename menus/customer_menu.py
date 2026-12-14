from utils.input_helper import get_text, get_number, confirm, run_menu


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

    def add(self):
        name = get_text("Customer name: ")
        phone = get_text("Phone: ")
        try:
            customer = self.manager.add(name, phone)
            print(f"Customer '{customer.name}' added with ID {customer.customer_id}.")
        except ValueError as error:
            print(error)

    def view_all(self):
        self.print_table(self.manager.customers, "No customers yet.")

    def search(self):
        keyword = get_text("Search name or phone: ")
        self.print_table(self.manager.search(keyword), f"No customer matches '{keyword}'.")

    def update(self):
        customer_id = get_number("Customer ID: ", number_type=int)
        try:
            customer = self.manager.get_customer(customer_id)
            print(f"Current: {customer.name}, {customer.phone}  (press Enter to keep)")
            name = get_text("New name: ", allow_empty=True)
            phone = get_text("New phone: ", allow_empty=True)
            self.manager.update(customer_id, name, phone)
            print("Customer updated.")
        except ValueError as error:
            print(error)

    def delete(self):
        customer_id = get_number("Customer ID: ", number_type=int)
        try:
            customer = self.manager.get_customer(customer_id)
            if confirm(f"Delete '{customer.name}'?"):
                self.manager.delete(customer_id)
                print("Customer deleted.")
        except ValueError as error:
            print(error)
