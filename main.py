from config import STORE_NAME
from managers.product_manager import ProductManager
from managers.customer_manager import CustomerManager
from managers.sales_manager import SalesManager
from menus.product_menu import ProductMenu
from menus.customer_menu import CustomerMenu
from menus.sale_menu import SaleMenu
from menus.records_menu import RecordsMenu
from utils.input_helper import run_menu


def main():
    # Each manager loads its data from its JSON file.
    product_manager = ProductManager()
    customer_manager = CustomerManager()
    sales_manager = SalesManager()

    # Menu options: number -> (label, function to run).
    main_menu = {
        "1": ("Product Management", ProductMenu(product_manager).show),
        "2": ("Customer Management", CustomerMenu(customer_manager).show),
        "3": ("New Sale (Cart & Billing)", SaleMenu(product_manager, customer_manager, sales_manager).show),
        "4": ("Sales Records", RecordsMenu(sales_manager).show),
    }

    run_menu(f"{STORE_NAME} POS", main_menu, exit_label="Exit")
    print("Goodbye!")


if __name__ == "__main__":
    main()
