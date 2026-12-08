"""Define the ConsoleUI class."""

import sys

from application.app_services import AppServices


class ConsoleUI:
    """Show the menu and ask the user for expense data."""

    def __init__(self, config: dict, storage: str) -> None:
        """Initialize object."""
        self._config_dict = config
        self.app_services = AppServices(config, storage)

    # Public Methods

    def display_menu(self) -> None:
        """Display the menu."""
        print("\n\n\t\tExpense Tracker Menu")
        print()
        print("\t1. Add expense")
        print("\t2. View all expenses")
        print("\t3. Filter expenses by category")
        print("\t4. Filter expenses by date")
        print("\t5. Export to CSV")
        print("\t6. Exit")
        print()

    def process_menu_choice(self) -> None:
        """Process the user's menu choice."""
        menu_choice = input("\tChoose an option: ")
        match menu_choice:
            case "1": self.add_expense()
            case "2": self.list_expenses()
            case "3": self.filter_by_category()
            case "4": self.filter_by_date()
            case "5": self.export_to_csv()
            case "6":
                print("Good bye")
                sys.exit()
            case _: print(f"Invalid option {menu_choice}")

    def add_expense(self) -> None:
        """Ask for a new expense and save it."""
        date = input("Add date (YYYY-MM-DD): ")
        category = input("Add Category (Food, Rent, Transportation, Bills, Others): ").capitalize()
        description = input("What did you buy or pay for? ")
        amount = input("What was the Amount: ")
        try:
            new_expense = {
                "date": date,
                "category": category,
                "description": description,
                "amount": float(amount)
            }
        except ValueError:
            print("The amount must be a number.")
            return
        if self.app_services.create_expense(new_expense):
            print("Expense saved.")
        else:
            print("Expense not saved. Check the category and try again.")

    def list_expenses(self) -> None:
        """Show all expenses."""
        expenses = self.app_services.get_all_expenses()
        self.print_expense_list(expenses, "No expenses found.")

    def filter_by_category(self) -> None:
        """Show the expenses for one category."""
        category = input("Which category do you want to find "
                         "(Food, Rent, Transportation, Bills, Others)?: ").capitalize()
        expenses = self.app_services.get_expenses_by_category(category)
        self.print_expense_list(expenses, "No expenses found for that category.")

    def filter_by_date(self) -> None:
        """Show the expenses for one date."""
        date = input("Which date do you want to find (YYYY-MM-DD)?: ")
        expenses = self.app_services.get_expenses_by_date(date)
        self.print_expense_list(expenses, "No expenses found for that date.")

    def export_to_csv(self) -> None:
        """Export all expenses to a CSV file."""
        if self.app_services.export_expenses_to_csv():
            print("Expenses exported to expenses.csv.")
        else:
            print("No expenses to export.")

    def print_expense_list(self, expenses, empty_message) -> None:
        """Print each expense or a message when the list is empty."""
        if expenses:
            for saved_expense in expenses:
                print("Date:", saved_expense["date"])
                print("Category:", saved_expense["category"])
                print("Description:", saved_expense["description"])
                print("Amount:", saved_expense["amount"])
                print()
        else:
            print(empty_message)

    def start(self) -> None:
        """Start the application."""
        while True:
            self.display_menu()
            self.process_menu_choice()
            