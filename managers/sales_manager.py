import os
from datetime import datetime

from config import SALES_FILE, RECEIPTS_FOLDER
from models.sale import Sale
from utils.file_handler import load_data, save_data


class SalesManager:
    """Keeps the list of sales, saves them to the file and writes receipts."""

    def __init__(self):
        self.sales = [Sale.from_dict(item) for item in load_data(SALES_FILE)]

    def save(self):
        save_data(SALES_FILE, [sale.to_dict() for sale in self.sales])

    def next_id(self):
        """Biggest existing ID + 1 (or 1 if there are no sales)."""
        return max((s.sale_id for s in self.sales), default=0) + 1

    def get_sale(self, sale_id):
        for sale in self.sales:
            if sale.sale_id == sale_id:
                return sale
        raise ValueError(f"No sale with ID {sale_id}.")

    def record_sale(self, cart, customer_name):
        """Turn a finished cart into a Sale, save it and write its receipt file."""
        items = [
            {"name": item["product"].name, "quantity": item["quantity"], "price": item["product"].price}
            for item in cart.items.values()
        ]
        sale = Sale(
            sale_id=self.next_id(),
            date=datetime.now().strftime("%Y-%m-%d %H:%M"),
            customer=customer_name,
            items=items,
            subtotal=round(cart.subtotal(), 2),
            discount_percent=cart.discount_percent,
            discount=round(cart.discount_amount(), 2),
            tax=round(cart.tax_amount(), 2),
            total=round(cart.total(), 2),
        )
        self.sales.append(sale)
        self.save()
        self.save_receipt(sale)
        return sale

    def receipt_path(self, sale_id):
        return os.path.join(RECEIPTS_FOLDER, f"receipt_{sale_id}.txt")

    def save_receipt(self, sale):
        os.makedirs(RECEIPTS_FOLDER, exist_ok=True)   # create the folder if it is missing
        with open(self.receipt_path(sale.sale_id), "w") as file:
            file.write(sale.receipt_text())

    def todays_sales(self):
        today = datetime.now().strftime("%Y-%m-%d")
        return [sale for sale in self.sales if sale.date.startswith(today)]
