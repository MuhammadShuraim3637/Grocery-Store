import os

# All settings in one place. Change a value here and the whole app uses it.

STORE_NAME = "City Grocery Store"

# Build file paths from this file's folder, so the app works from any location.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")

PRODUCTS_FILE = os.path.join(DATA_DIR, "products.json")
CUSTOMERS_FILE = os.path.join(DATA_DIR, "customers.json")
SALES_FILE = os.path.join(DATA_DIR, "sales.json")
RECEIPTS_FOLDER = os.path.join(DATA_DIR, "receipts")

TAX_RATE = 0.05          # 5% sales tax
LOW_STOCK_LIMIT = 5      # warn when stock goes below this
PHONE_LENGTH = 11        # customer phone must have exactly this many digits
MAX_DISCOUNT = 50        # highest discount (%) the cashier can give
