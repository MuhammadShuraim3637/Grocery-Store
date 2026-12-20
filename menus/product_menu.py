from config import MAX_PRICE, MAX_STOCK
from utils.input_helper import get_text, get_name, get_number, confirm, run_menu, show_error


class ProductMenu:
    """Screens for Product Management. Takes input and shows results;
    the real work is done by ProductManager."""

    def __init__(self, manager):
        self.manager = manager

    def show(self):
        run_menu("Product Management", {
            "1": ("Add Product", self.add),
            "2": ("View All Products", self.view_all),
            "3": ("Update Product", self.update),
            "4": ("Delete Product", self.delete),
            "5": ("Search Product", self.search),
            "6": ("Add Stock", self.add_stock),
            "7": ("Low Stock Products", self.low_stock),
        })

    def print_table(self, products, empty_message):
        """Print any list of products as a table. Used by view, search and low stock."""
        if not products:
            print(empty_message)
            return
        print(f"\n{'ID':<5}{'Name':<20}{'Price':>10}{'Stock':>8}")
        print("-" * 43)
        for product in products:
            print(product)

    def ask_product(self):
        """Ask for a product ID and return the product, or None if it does not exist."""
        product_id = get_number("Product ID: ", number_type=int, min_value=1)
        try:
            return self.manager.get_product(product_id)
        except ValueError as error:
            show_error(error)
            return None

    def add(self):
        name = get_name("Product name: ")
        if self.manager.find_by_name(name):
            show_error(f"Product '{name}' already exists.")
            return
        price = get_number("Price: ", min_value=1, max_value=MAX_PRICE)
        stock = get_number("Stock: ", number_type=int, max_value=MAX_STOCK)
        try:
            product = self.manager.add(name, price, stock)
            print(f"Product '{product.name}' added with ID {product.product_id}.")
        except ValueError as error:
            show_error(error)

    def view_all(self):
        self.print_table(self.manager.products, "No products yet.")

    def update(self):
        product = self.ask_product()
        if product is None:
            return
        print(f"Current: {product.name}, Rs {product.price:.2f}  (press Enter to keep)")
        name = get_name("New name: ", allow_empty=True)
        other = self.manager.find_by_name(name) if name else None
        if other and other is not product:
            show_error(f"Product '{name}' already exists.")
            return
        price = get_number("New price: ", min_value=1, max_value=MAX_PRICE, allow_empty=True)
        if not name and price is None:
            print("Nothing changed.")
            return
        try:
            self.manager.update(product.product_id, name, price)
            print("Product updated.")
        except ValueError as error:
            show_error(error)

    def delete(self):
        product = self.ask_product()
        if product and confirm(f"Delete '{product.name}'?"):
            self.manager.delete(product.product_id)
            print("Product deleted.")

    def search(self):
        keyword = get_text("Search name: ")
        self.print_table(self.manager.search(keyword), f"No product matches '{keyword}'.")

    def add_stock(self):
        product = self.ask_product()
        if product is None:
            return
        space_left = MAX_STOCK - product.stock
        if space_left < 1:
            show_error(f"'{product.name}' already has the maximum stock ({MAX_STOCK}).")
            return
        quantity = get_number(f"Quantity to add to '{product.name}': ",
                              number_type=int, min_value=1, max_value=space_left)
        self.manager.add_stock(product.product_id, quantity)
        print(f"Stock updated. '{product.name}' now has {product.stock}.")

    def low_stock(self):
        self.print_table(self.manager.low_stock_products(), "All products have enough stock.")
