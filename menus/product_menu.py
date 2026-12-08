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
        })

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
        if not self.manager.products:
            print("No products yet.")
            return
        print(f"\n{'ID':<5}{'Name':<20}{'Price':>10}{'Stock':>8}")
        print("-" * 43)
        for product in self.manager.products:
            print(product)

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
