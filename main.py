from config import STORE_NAME
from managers.product_manager import ProductManager
from managers.customer_manager import CustomerManager
from menus.product_menu import ProductMenu
from menus.customer_menu import CustomerMenu
from menus.sale_menu import SaleMenu
from utils.input_helper import run_menu


def main():
    product_manager = ProductManager()     # loads products from the file
    customer_manager = CustomerManager()   # loads customers from the file

    # Menu options: number -> (label, function to run).
    # New features are added here each sprint.
    main_menu = {
        "1": ("Product Management", ProductMenu(product_manager).show),
        "2": ("Customer Management", CustomerMenu(customer_manager).show),
        "3": ("New Sale (Cart & Billing)", SaleMenu(product_manager, customer_manager).show),
        "4": ("Sales Records", None),
    }

    run_menu(f"{STORE_NAME} POS", main_menu, exit_label="Exit")
    print("Goodbye!")


if __name__ == "__main__":
    main()
