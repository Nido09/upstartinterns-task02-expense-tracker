"""
Task 02 - Expense Tracker
UpStartInterns - Python Programming Internship

This script:
  1. Records expenses (date, category, amount) entered by the user.
  2. Checks the date and amount before saving each expense.
  3. Stores every expense as a dictionary.
  4. Shows the total spending for each category.
  5. Writes all expenses to a CSV file that opens in Excel or any spreadsheet.
"""

import csv
from datetime import datetime

CSV_FILENAME = "expenses.csv"
MAX_AMOUNT = 10000000  # sanity limit to catch typing mistakes


def get_valid_date():
    """Keep asking until the user enters a real date in YYYY-MM-DD format."""
    while True:
        date_text = input("Enter date (YYYY-MM-DD): ").strip()
        try:
            parsed_date = datetime.strptime(date_text, "%Y-%m-%d")
            return parsed_date.strftime("%Y-%m-%d")  # store in a neat format
        except ValueError:
            print("Invalid date. Please use YYYY-MM-DD, e.g. 2026-01-14.")


def get_category():
    """Keep asking until the user enters a non-empty category."""
    while True:
        category = input("Enter category (e.g. Food, Travel): ").strip().title()
        if category != "":
            return category
        print("Category cannot be empty.")


def get_valid_amount():
    """Keep asking until the user enters a valid amount greater than 0."""
    while True:
        amount_text = input("Enter amount: ").strip()
        try:
            amount = round(float(amount_text), 2)
        except ValueError:
            print("Invalid amount. Please enter a number, e.g. 250.50.")
            continue
        if 0 < amount <= MAX_AMOUNT:
            return amount
        print("Amount must be greater than 0 and not unrealistically large.")


def add_expense(expenses):
    """Ask for one expense, validate it, and add it to the list as a dictionary."""
    date = get_valid_date()
    category = get_category()
    amount = get_valid_amount()

    expense = {"date": date, "category": category, "amount": amount}
    expenses.append(expense)
    print("Expense added.")


def calculate_category_totals(expenses):
    """Return a dictionary with the total spending for each category."""
    totals = {}
    for expense in expenses:
        category = expense["category"]
        if category in totals:
            totals[category] = totals[category] + expense["amount"]
        else:
            totals[category] = expense["amount"]
    return totals


def print_summary(expenses):
    """Print the total spending per category and the grand total."""
    totals = calculate_category_totals(expenses)
    print()
    print("----- Spending by Category -----")
    for category in sorted(totals):
        print(f"{category:<15}: {totals[category]:.2f}")
    print("-" * 28)
    print(f"{'Grand Total':<15}: {sum(totals.values()):.2f}")


def save_to_csv(expenses):
    """Write all expenses to a CSV file. Returns True if saved, else False."""
    try:
        with open(CSV_FILENAME, "w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=["date", "category", "amount"])
            writer.writeheader()
            writer.writerows(expenses)
    except PermissionError:
        print(f"Could not save. Please close '{CSV_FILENAME}' if it is open and try again.")
        return False
    return True


def main():
    print("=" * 40)
    print("           EXPENSE TRACKER")
    print("=" * 40)

    expenses = []  # each expense will be a dictionary inside this list

    while True:
        print()
        add_expense(expenses)
        again = input("Add another expense? (y/n): ").strip().lower()
        if again != "y":
            break

    print_summary(expenses)

    if save_to_csv(expenses):
        print()
        print(f"{len(expenses)} expense(s) saved to '{CSV_FILENAME}'.")


if __name__ == "__main__":
    main()
