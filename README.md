# Grocery Store POS System

A terminal-based Point of Sale system for a small grocery store, written in Core Python (no external libraries).

## How to run

```
python main.py
```

## Folder structure (Layered / MVC-style)

```
grocery-pos/
├── main.py              # Program start and main menu
├── config.py            # Settings (file paths, tax rate, low stock limit)
├── models/              # MODEL: classes, one object type per file
│   ├── product.py       #   Product
│   ├── customer.py      #   Customer
│   ├── cart.py          #   Cart and bill calculation
│   └── sale.py          #   Sale and receipt text
├── managers/            # CONTROLLER: logic and rules, saves changes to files
│   ├── product_manager.py
│   ├── customer_manager.py
│   └── sales_manager.py
├── menus/               # VIEW: screens that take input and print results
│   ├── product_menu.py
│   ├── customer_menu.py
│   ├── sale_menu.py
│   └── records_menu.py
├── utils/
│   ├── file_handler.py  # Read and write JSON files
│   └── input_helper.py  # Safe input (try/except) and the reusable menu loop
└── data/                # Saved data (JSON) and receipts (.txt)
```

## Features

| Feature | Details |
|---|---|
| Product Management | Add, view, update, delete products |
| Inventory | Stock tracking, low stock warning |
| Product Search | Search by part of the name |
| Stock Updates | Add new stock; stock drops automatically after a sale |
| Customer Management | Add, view, search, update, delete customers |
| Shopping Cart | Add or remove items, quantity checked against stock |
| Bill Calculation | Subtotal, discount, tax, total |
| Sales Records | All sales saved; today's total |
| Receipt Generation | Each sale saved as a `.txt` receipt |

## Input validation

Wrong input never crashes the app. It shows what is wrong and asks again.

| Input | Rules |
|---|---|
| Menu choice | Must be one of the listed numbers |
| Product name | 2-20 characters, at least one letter, letters/numbers/spaces and `. - ' & ( ) /` only, no duplicates |
| Customer name | Same as product name, but no numbers |
| Phone | Digits only, exactly 11, starts with `03`, no duplicates |
| Price | Number from 1 to 1,000,000 (rounded to 2 decimals) |
| Stock, quantity, IDs | Whole numbers only; quantity cannot be more than the stock left |
| Discount | 0 to 50 % |
| Yes/No | Only `y`, `yes`, `n` or `no` |

`nan`, `inf`, commas, `%` and empty input are all rejected. Ctrl+C closes the app safely,
and a damaged data file stops the app with a message instead of being overwritten.
Limits are set in `config.py`.

## Sprint plan (one sprint per week)

| Sprint | Work | Python concepts shown |
|---|---|---|
| 0 ✅ | Folder structure, settings, main menu | Variables, loops, conditionals, dictionaries, modules |
| 1 ✅ | Product class, product CRUD saved to JSON, safe input | OOP, lists, file handling, exception handling |
| 2 ✅ | Product search, stock update, low stock warning | Functions, loops, conditionals |
| 3 ✅ | Customer management (add, view, search, update, delete) | OOP, dictionaries |
| 4 ✅ | Shopping cart and bill calculation (discount, tax) | Lists, loops, calculations |
| 5 ✅ | Sales records and receipt generation, final testing | File handling, all concepts together |
