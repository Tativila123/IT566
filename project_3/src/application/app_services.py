"""Define the AppServices class."""

import csv

from persistence.json_persistence_wrapper import JsonPersistenceWrapper
from persistence.mysql_persistence_wrapper import MySQLPersistenceWrapper


class AppServices:
    """Connect the user interface with the JSON file and the MySQL database."""

    def __init__(self, config: dict, storage: str) -> None:
        """Initialize object."""
        self._config_dict = config
        self.storage = storage
        self.CATEGORIES = ["Food", "Rent", "Transportation", "Bills", "Others"]
        self.JSON = JsonPersistenceWrapper()
        self.DB = None
        if self.storage in ("mysql", "both"):
            self.DB = MySQLPersistenceWrapper(config)

    def get_all_expenses(self):
        """Return all expenses from the storage the user chose."""
        try:
            if self.storage == "json":
                return self.JSON.get_all_expenses()
            return self.DB.get_all_expenses()
        except Exception as e:
            print(f"Exception in app services: {e}")
            return []

    def create_expense(self, expense):
        """Save a new expense in the storage the user chose."""
        if expense["category"] not in self.CATEGORIES:
            return False
        try:
            if self.storage in ("json", "both"):
                self.JSON.create_expense(expense)
            if self.storage in ("mysql", "both"):
                if self.DB.create_expense(expense) == 0:
                    return False
            return True
        except Exception as e:
            print(f"Exception in app services: {e}")
            return False

    def get_expenses_by_category(self, category):
        """Return the expenses that match a category."""
        matching_expenses = []
        for saved_expense in self.get_all_expenses():
            if saved_expense["category"] == category:
                matching_expenses.append(saved_expense)
        return matching_expenses

    def get_expenses_by_date(self, date):
        """Return the expenses that match a date."""
        matching_expenses = []
        for saved_expense in self.get_all_expenses():
            if saved_expense["date"] == date:
                matching_expenses.append(saved_expense)
        return matching_expenses

    def export_expenses_to_csv(self, file_name="expenses.csv"):
        """Write all expenses to a CSV file."""
        expenses = self.get_all_expenses()
        if not expenses:
            return False
        with open(file_name, "w", newline="") as file:
            exporter = csv.writer(file)
            exporter.writerow(["date", "category", "description", "amount"])
            for saved_expense in expenses:
                exporter.writerow([
                    saved_expense["date"],
                    saved_expense["category"],
                    saved_expense["description"],
                    saved_expense["amount"]
                ])
        return True