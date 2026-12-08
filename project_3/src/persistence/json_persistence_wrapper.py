"""Define the JsonPersistenceWrapper class."""

import json


class JsonPersistenceWrapper:
    """Save and read expenses in a JSON file."""

    def __init__(self, file_name="expenses.json") -> None:
        self._file_name = file_name

    def get_all_expenses(self):
        """Read all expenses from the JSON file."""
        try:
            with open(self._file_name, "r") as file:
                return json.load(file)
        except FileNotFoundError:
            return []

    def create_expense(self, expense):
        """Save one new expense in the JSON file."""
        expenses = self.get_all_expenses()
        expenses.append(expense)
        with open(self._file_name, "w") as file:
            json.dump(expenses, file, indent=4)