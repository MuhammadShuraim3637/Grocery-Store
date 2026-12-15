from config import PRODUCTS_FILE
from models.product import Product
from utils.file_handler import load_data, save_data


class ProductManager:
    """Keeps the list of products and saves every change to the file."""

    def __init__(self):
        self.products = [Product.from_dict(item) for item in load_data(PRODUCTS_FILE)]

    def save(self):
        save_data(PRODUCTS_FILE, [product.to_dict() for product in self.products])

    def next_id(self):
        """Biggest existing ID + 1 (or 1 if there are no products)."""
        return max((p.product_id for p in self.products), default=0) + 1

    def find_by_id(self, product_id):
        for product in self.products:
            if product.product_id == product_id:
                return product
        return None

    def find_by_name(self, name):
        """Exact name match, ignoring capital/small letters."""
        for product in self.products:
            if product.name.lower() == name.lower():
                return product
        return None

    def get_product(self, product_id):
        """Like find_by_id, but raises an error if the product does not exist."""
        product = self.find_by_id(product_id)
        if product is None:
            raise ValueError(f"No product with ID {product_id}.")
        return product

    # ---------- CRUD ----------

    def add(self, name, price, stock):
        if self.find_by_name(name):
            raise ValueError(f"Product '{name}' already exists.")
        product = Product(self.next_id(), name, price, stock)
        self.products.append(product)
        self.save()
        return product

    def update(self, product_id, name=None, price=None):
        """Change name and/or price. A value left as None is not changed."""
        product = self.get_product(product_id)
        if name:
            other = self.find_by_name(name)
            if other and other is not product:
                raise ValueError(f"Product '{name}' already exists.")
            product.name = name
        if price is not None:
            product.price = price
        self.save()
        return product

    def delete(self, product_id):
        product = self.get_product(product_id)
        self.products.remove(product)
        self.save()
        return product

    # ---------- Search and Inventory ----------

    def search(self, keyword):
        """Products whose name contains the keyword (capital/small letters ignored)."""
        keyword = keyword.lower()
        return [p for p in self.products if keyword in p.name.lower()]

    def low_stock_products(self):
        return [p for p in self.products if p.is_low_stock()]

    def add_stock(self, product_id, quantity):
        """New stock arrived: increase the product's stock."""
        product = self.get_product(product_id)
        product.stock += quantity
        self.save()
        return product

    def reduce_stock(self, product_id, quantity):
        """Products were sold: decrease the product's stock."""
        product = self.get_product(product_id)
        if quantity > product.stock:
            raise ValueError(f"Not enough stock for '{product.name}'.")
        product.stock -= quantity
        self.save()
        return product
