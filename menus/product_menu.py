from utils.input_helper import get_text, get_number, confirm, run_menu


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

    def add(self):
        name = get_text("Product name: ")
        price = get_number("Price: ")
        stock = get_number("Stock: ", number_type=int)
        try:
            product = self.manager.add(name, price, stock)
            print(f"Product '{product.name}' added with ID {product.product_id}.")
        except ValueError as error:
            print(error)

    def view_all(self):
        self.print_table(self.manager.products, "No products yet.")

    def update(self):
        product_id = get_number("Product ID: ", number_type=int)
        try:
            product = self.manager.get_product(product_id)
            print(f"Current: {product.name}, Rs {product.price:.2f}  (press Enter to keep)")
            name = get_text("New name: ", allow_empty=True)
            price = get_number("New price: ", allow_empty=True)
            self.manager.update(product_id, name, price)
            print("Product updated.")
        except ValueError as error:
            print(error)

    def delete(self):
        product_id = get_number("Product ID: ", number_type=int)
        try:
            product = self.manager.get_product(product_id)
            if confirm(f"Delete '{product.name}'?"):
                self.manager.delete(product_id)
                print("Product deleted.")
        except ValueError as error:
            print(error)

    def search(self):
        keyword = get_text("Search name: ")
        self.print_table(self.manager.search(keyword), f"No product matches '{keyword}'.")

    def add_stock(self):
        product_id = get_number("Product ID: ", number_type=int)
        try:
            product = self.manager.get_product(product_id)
            quantity = get_number(f"Quantity to add to '{product.name}': ", number_type=int, min_value=1)
            self.manager.add_stock(product_id, quantity)
            print(f"Stock updated. '{product.name}' now has {product.stock}.")
        except ValueError as error:
            print(error)

    def low_stock(self):
        self.print_table(self.manager.low_stock_products(), "All products have enough stock.")
