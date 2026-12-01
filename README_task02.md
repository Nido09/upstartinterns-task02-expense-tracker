# Expense Tracker

A simple command-line Python script that records expenses, totals spending by category, and saves everything to a CSV file you can open in Excel or any spreadsheet app.

Created as **Task 02** of the Python Programming Internship at **UpStartInterns**.

## Features

- Records expenses with a **date**, **category** and **amount**.
- Stores each expense as a **dictionary**, e.g. `{"date": "2026-01-14", "category": "Food", "amount": 250.5}`.
- **Validates** the date (must be a real date in `YYYY-MM-DD` format) and the amount (must be a number greater than 0) before saving. Invalid input is rejected and asked again.
- Shows **total spending by category** and a grand total.
- Writes all expenses to `expenses.csv`.

## Requirements

- Python 3.x
- Only standard library modules are used (`csv`, `datetime`). Nothing to install.

## How to Run

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Run:

```bash
python task02_expense_tracker.py
```

(On some systems use `python3` or `py` instead of `python`.)

4. Enter the date, category and amount when asked. Type `y` to add another expense, or `n` to finish.
5. Open the generated `expenses.csv` in Excel, Google Sheets or any spreadsheet app.

## Example Run

```
========================================
           EXPENSE TRACKER
========================================

Enter date (YYYY-MM-DD): 2026-01-14
Enter category (e.g. Food, Travel): food
Enter amount: 250.50
Expense added.
Add another expense? (y/n): y

Enter date (YYYY-MM-DD): 2026-01-15
Enter category (e.g. Food, Travel): travel
Enter amount: 120
Expense added.
Add another expense? (y/n): n

----- Spending by Category -----
Food           : 250.50
Travel         : 120.00
----------------------------
Grand Total    : 370.50

2 expense(s) saved to 'expenses.csv'.
```

## Example CSV Output

```
date,category,amount
2026-01-14,Food,250.5
2026-01-15,Travel,120.0
```

## Decisions Made

- **Category names are tidied** (spaces removed, first letter capitalised), so `food`, `FOOD` and ` Food ` are counted together.
- **Each run creates a fresh `expenses.csv`**, replacing the old one, to keep the script simple.
- **Amounts are rounded to 2 decimal places** and must be greater than 0.
- If `expenses.csv` is open in Excel while saving, the script shows a friendly message instead of crashing.

## Functions

| Function | Purpose |
|----------|---------|
| `get_valid_date()` | Asks for a date until a valid one is entered |
| `get_category()` | Asks for a non-empty category |
| `get_valid_amount()` | Asks for an amount until a valid one is entered |
| `add_expense(expenses)` | Collects one expense and adds it as a dictionary |
| `calculate_category_totals(expenses)` | Returns total spending per category |
| `print_summary(expenses)` | Prints the category totals and grand total |
| `save_to_csv(expenses)` | Writes all expenses to the CSV file |

## Author

Nido, Python Programming Intern, UpStartInterns
