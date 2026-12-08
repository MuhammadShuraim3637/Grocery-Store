import json


def load_data(path):
    """Read a JSON file and return its data as a list."""
    try:
        with open(path, "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []   # missing or broken file: start with an empty list


def save_data(path, data):
    """Write a list to a JSON file."""
    with open(path, "w") as file:
        json.dump(data, file, indent=4)
