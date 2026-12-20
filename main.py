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
    # If a file is damaged, stop here instead of overwriting it with empty data.
    try:
        product_manager = ProductManager()
        customer_manager = CustomerManager()
        sales_manager = SalesManager()
    except ValueError as error:
        print(f"Error: {error}")
        print("Fix or delete the damaged file in the 'data' folder, then run again.")
        return
    except TypeError:      # a record has wrong or missing fields
        print("Error: A data file has records with wrong or missing fields.")
        print("Fix or delete the damaged file in the 'data' folder, then run again.")
        return

    # Menu options: number -> (label, function to run).
    main_menu = {
        "1": ("Product Management", ProductMenu(product_manager).show),
        "2": ("Customer Management", CustomerMenu(customer_manager).show),
        "3": ("New Sale (Cart & Billing)", SaleMenu(product_manager, customer_manager, sales_manager).show),
        "4": ("Sales Records", RecordsMenu(sales_manager).show),
    }

    try:
        run_menu(f"{STORE_NAME} POS", main_menu, exit_label="Exit")
        print("Goodbye!")
    except (KeyboardInterrupt, EOFError):   # Ctrl+C or Ctrl+Z pressed
        print("\nProgram closed. All saved data is safe.")


if __name__ == "__main__":
    main()
