from utils.input_helper import get_number, run_menu, show_error


class RecordsMenu:
    """Screens for Sales Records. The real work is done by SalesManager."""

    def __init__(self, manager):
        self.manager = manager

    def show(self):
        run_menu("Sales Records", {
            "1": ("View All Sales", self.view_all),
            "2": ("View Receipt", self.view_receipt),
            "3": ("Today's Total", self.todays_total),
        })

    def print_table(self, sales, empty_message):
        if not sales:
            print(empty_message)
            return
        print(f"\n{'ID':<5}{'Date':<18}{'Customer':<20}{'Items':>6}{'Total':>12}")
        print("-" * 61)
        for sale in sales:
            print(sale)

    def view_all(self):
        self.print_table(self.manager.sales, "No sales yet.")

    def view_receipt(self):
        if not self.manager.sales:
            show_error("No sales yet.")
            return
        sale_id = get_number("Sale ID: ", number_type=int, min_value=1)
        try:
            print("\n" + self.manager.get_sale(sale_id).receipt_text())
        except ValueError as error:
            show_error(error)

    def todays_total(self):
        sales = self.manager.todays_sales()
        self.print_table(sales, "No sales today.")
        total = sum(sale.total for sale in sales)
        print(f"\nSales today: {len(sales)}    Total earned: Rs {total:.2f}")
