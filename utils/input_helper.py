import math

from config import NAME_MAX_LENGTH, PHONE_LENGTH, PHONE_PREFIX

# Symbols allowed in names, besides letters (and digits for product names).
NAME_SYMBOLS = " .-'&()/"


def show_error(message):
    print(f"  Error: {message}")


def get_text(prompt, allow_empty=False):
    """Ask for any text (used for search). Repeats until something is typed."""
    while True:
        value = input(prompt).strip()
        if value or allow_empty:
            return value
        show_error("This field cannot be empty.")


# ---------- Names ----------

def name_error(name, allow_digits):
    """Return what is wrong with the name, or None if it is fine."""
    if not name:
        return "Name cannot be empty."
    if len(name) < 2:
        return "Name must have at least 2 characters."
    if len(name) > NAME_MAX_LENGTH:
        return f"Name is too long ({len(name)} characters). Maximum is {NAME_MAX_LENGTH}."
    if not any(ch.isalpha() for ch in name):
        return "Name must contain at least one letter."
    bad = {ch for ch in name if not (ch.isalpha() or ch in NAME_SYMBOLS or (allow_digits and ch.isdigit()))}
    if bad:
        allowed = "letters, numbers" if allow_digits else "letters"
        return f"Name cannot contain  {' '.join(sorted(bad))}  - use only {allowed}, spaces and {NAME_SYMBOLS.strip()}"
    return None


def get_name(prompt, allow_digits=True, allow_empty=False):
    """Ask for a name. Extra spaces are removed. Repeats until the name is valid.
    Product names may have digits (e.g. 'Milk 1L'); customer names may not."""
    while True:
        name = " ".join(input(prompt).split())
        if not name and allow_empty:
            return name
        error = name_error(name, allow_digits)
        if error is None:
            return name
        show_error(error)


# ---------- Phone ----------

def phone_error(phone):
    """Return what is wrong with the phone number, or None if it is fine."""
    example = "03001234567"
    if not phone:
        return "Phone cannot be empty."
    if not (phone.isascii() and phone.isdigit()):
        return f"Phone must contain digits only (no spaces, dashes or +). Example: {example}"
    if len(phone) != PHONE_LENGTH:
        return f"Phone must be exactly {PHONE_LENGTH} digits. You entered {len(phone)}."
    if not phone.startswith(PHONE_PREFIX):
        return f"Phone must start with {PHONE_PREFIX}."
    return None


def get_phone(prompt, allow_empty=False):
    """Ask for a phone number. Repeats until it is valid."""
    while True:
        phone = input(prompt).strip()
        if not phone and allow_empty:
            return phone
        error = phone_error(phone)
        if error is None:
            return phone
        show_error(error)


# ---------- Numbers ----------

def get_number(prompt, number_type=float, min_value=0, max_value=None, allow_empty=False):
    """Ask for a number between min_value and max_value. Repeats until valid.
    number_type=int for whole numbers (stock, quantity, IDs), float for money.
    If allow_empty is True and the user presses Enter, returns None."""
    if number_type is int:
        kind, example = "whole number (no decimals)", "5"
    else:
        kind, example = "number", "250 or 99.50"

    while True:
        value = input(prompt).strip()
        if not value:
            if allow_empty:
                return None
            show_error("This field cannot be empty.")
            continue
        try:
            number = number_type(value)
        except ValueError:
            show_error(f"'{value}' is not a valid {kind}. Example: {example}")
            continue
        if not math.isfinite(number):          # blocks 'nan' and 'inf'
            show_error(f"'{value}' is not a valid {kind}. Example: {example}")
        elif number < min_value:
            show_error(f"Value must be at least {min_value}. You entered {value}.")
        elif max_value is not None and number > max_value:
            show_error(f"Value must be at most {max_value}. You entered {value}.")
        else:
            return round(number, 2) if number_type is float else number


# ---------- Yes / No and menus ----------

def confirm(prompt):
    """Ask a yes/no question. Repeats until the answer is y/yes or n/no."""
    while True:
        answer = input(f"{prompt} (y/n): ").strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        show_error("Please type y for yes or n for no.")


def run_menu(title, options, exit_label="Back"):
    """Show a menu again and again until the user picks 0.
    options is a dictionary: {"1": ("Label", function_to_run), ...}
    If a function returns True, the menu closes (used after checkout)."""
    while True:
        print(f"\n===== {title} =====")
        for key, (label, _) in options.items():
            print(f"{key}. {label}")
        print(f"0. {exit_label}")

        choice = input("Enter choice: ").strip()
        if choice == "0":
            return
        if not choice:
            show_error("Please enter a choice.")
            continue
        if choice not in options:
            valid = ", ".join(list(options) + ["0"])
            show_error(f"'{choice}' is not a valid choice. Enter one of: {valid}")
            continue

        label, action = options[choice]
        if action:
            if action() is True:
                return
        else:
            print(f"'{label}' is coming in a later sprint.")
