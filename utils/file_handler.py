import json
import os


def load_data(path):
    """Read a JSON file and return its data as a list.
    A missing or empty file gives an empty list. A damaged file raises ValueError,
    so the app stops instead of silently overwriting the data."""
    try:
        with open(path, "r", encoding="utf-8") as file:
            text = file.read()
    except FileNotFoundError:
        return []

    if not text.strip():
        return []
    name = os.path.basename(path)
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        raise ValueError(f"{name} is damaged: it is not valid JSON.")
    if not isinstance(data, list):
        raise ValueError(f"{name} is damaged: it must contain a list.")
    return data


def save_data(path, data):
    """Write a list to a JSON file. Creates the folder if it is missing."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)
