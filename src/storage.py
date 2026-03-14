import json
import os

DATA_FILE = os.path.join(os.path.dirname(__file__), "../data/expenses.json")


def load_expenses():
    if not os.path.exists(DATA_FILE):
        return []

    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except:
        return []


def save_expenses(expenses):
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)

    with open(DATA_FILE, "w") as f:
        json.dump(expenses, f, indent=4)