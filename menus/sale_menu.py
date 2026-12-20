from config import TAX_RATE, MAX_DISCOUNT
from models.cart import Cart
from menus.product_menu import ProductMenu
from utils.input_helper import get_phone, get_number, confirm, run_menu, show_error


class SaleMenu:
    """Screens for a new sale: choose customer, fill the cart, checkout."""

    def __init__(self, product_manager, customer_manager, sales_manager):
        self.product_manager = product_manager
        self.customer_manager = customer_manager
        self.sales_manager = sales_manager
        self.product_menu = ProductMenu(product_manager)   # reused to list products

    def show(self):
        self.cart = Cart()                       # every sale starts with an empty cart
        self.customer = self.choose_customer()
        name = self.customer.name if self.customer else "Walk-in"

        run_menu(f"New Sale - {name}", {
            "1": ("View Products", self.product_menu.view_all),
            "2": ("Add Item to Cart", self.add_item),
            "3": ("Remove Item from Cart", self.remove_item),
            "4": ("View Cart", self.view_cart),
            "5": ("Checkout", self.checkout),
        }, exit_label="Cancel Sale")

    def choose_customer(self):
        """Find a customer by phone. Press Enter for a walk-in customer."""
        phone = get_phone("Customer phone (Enter for walk-in): ", allow_empty=True)
        if not phone:
            return None
        customer = self.customer_manager.find_by_phone(phone)
        if customer is None:
            print(f"No customer with phone {phone}. Continuing as walk-in.")
        return customer

    def add_item(self):
        product = self.product_menu.ask_product()
        if product is None:
            return
        available = self.cart.available(product)
        if available == 0:
            show_error(f"'{product.name}' is out of stock (or all of it is already in the cart).")
            return
        quantity = get_number(f"Quantity (1-{available}): ", number_type=int, min_value=1, max_value=available)
        self.cart.add_item(product, quantity)
        print(f"Added {quantity} x {product.name}.")

    def remove_item(self):
        if self.cart.is_empty():
            show_error("Cart is empty. Nothing to remove.")
            return
        product_id = get_number("Product ID to remove: ", number_type=int, min_value=1)
        try:
            product = self.cart.remove_item(product_id)
            print(f"'{product.name}' removed from cart.")
        except ValueError as error:
            show_error(error)

    def view_cart(self):
        if self.cart.is_empty():
            print("Cart is empty.")
            return
        print(f"\n{'Item':<20}{'Qty':>5}{'Price':>10}{'Total':>10}")
        print("-" * 45)
        for item in self.cart.items.values():
            product, quantity = item["product"], item["quantity"]
            print(f"{product.name:<20}{quantity:>5}{product.price:>10.2f}{product.price * quantity:>10.2f}")
        print("-" * 45)
        print(f"{'Subtotal':<35}{self.cart.subtotal():>10.2f}")
        if self.cart.discount_percent > 0:
            print(f"{f'Discount ({self.cart.discount_percent:g}%)':<35}{-self.cart.discount_amount():>10.2f}")
        print(f"{f'Tax ({TAX_RATE * 100:g}%)':<35}{self.cart.tax_amount():>10.2f}")
        print(f"{'TOTAL':<35}{self.cart.total():>10.2f}")

    def checkout(self):
        """Ask for discount, show the bill, and on confirm reduce the stock,
        save the sale and print the receipt. Returns True to close the sale menu."""
        if self.cart.is_empty():
            show_error("Cart is empty. Add items first.")
            return
        self.cart.discount_percent = get_number(f"Discount % (0-{MAX_DISCOUNT}): ", max_value=MAX_DISCOUNT)
        self.view_cart()

        if not confirm("Confirm sale?"):
            print("Checkout cancelled. You can still change the cart.")
            return

        for product_id, item in self.cart.items.items():
            self.product_manager.reduce_stock(product_id, item["quantity"])

        customer_name = self.customer.name if self.customer else "Walk-in"
        sale = self.sales_manager.record_sale(self.cart, customer_name)
        print("\n" + sale.receipt_text())
        print(f"\nSale completed. Receipt saved to {self.sales_manager.receipt_path(sale.sale_id)}")
        return True
