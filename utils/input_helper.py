def get_text(prompt, allow_empty=False):
    """Ask for text. Repeats until the user types something (unless empty is allowed)."""
    while True:
        value = input(prompt).strip()
        if value or allow_empty:
            return value
        print("This field cannot be empty.")


def get_number(prompt, number_type=float, min_value=0, max_value=None, allow_empty=False):
    """Ask for a number. Repeats until the input is a valid number between
    min_value and max_value. If allow_empty is True and the user presses Enter, returns None."""
    while True:
        value = input(prompt).strip()
        if not value and allow_empty:
            return None
        try:
            number = number_type(value)
        except ValueError:
            print("Please enter a valid number.")
            continue
        if number < min_value:
            print(f"Value must be at least {min_value}.")
        elif max_value is not None and number > max_value:
            print(f"Value must be at most {max_value}.")
        else:
            return number


def confirm(prompt):
    """Ask a yes/no question. Returns True only for 'y'."""
    return input(f"{prompt} (y/n): ").strip().lower() == "y"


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
        if choice not in options:
            print("Invalid choice, try again.")
            continue

        label, action = options[choice]
        if action:
            if action() is True:
                return
        else:
            print(f"'{label}' is coming in a later sprint.")
