import csv
import os
import calendar
from datetime import datetime

FILE_NAME = "expenses.csv"
FIELDS = ["date", "category", "amount"]

SAMPLE_EXPENSES = [
    ("2026-12-01", "Food", 250.0),
    ("2026-12-02", "Transport", 80.0),
    ("2026-12-03", "Food", 180.0),
    ("2026-12-04", "Education", 1200.0),
    ("2026-12-05", "Entertainment", 400.0),
    ("2026-12-07", "Food", 220.0),
    ("2026-12-08", "Transport", 120.0),
    ("2026-12-10", "Shopping", 1500.0),
    ("2026-12-11", "Food", 160.0),
    ("2026-12-13", "Bills", 900.0),
    ("2026-12-14", "Transport", 90.0),
    ("2026-12-16", "Entertainment", 350.0),
    ("2026-12-18", "Food", 300.0),
    ("2026-12-20", "Shopping", 800.0),
    ("2026-12-22", "Bills", 650.0),
]


def load_expenses():
    """Read all expenses from the CSV file (empty list if file not found)."""
    expenses = []
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, newline="") as f:
            for row in csv.DictReader(f):
                expenses.append((row["date"], row["category"], float(row["amount"])))
    return expenses


def save_expenses(expenses):
    """Write all expenses to the CSV file."""
    with open(FILE_NAME, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(FIELDS)
        writer.writerows(expenses)


def add_expense(expenses):
    date = input("Enter date (YYYY-MM-DD): ").strip()
    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date. Use the format YYYY-MM-DD.")
        return
    category = input("Enter category (e.g. Food, Transport): ").strip().title()
    try:
        amount = float(input("Enter amount: "))
    except ValueError:
        print("Invalid amount. Please enter a number.")
        return
    if category == "" or amount <= 0:
        print("Category cannot be empty and amount must be greater than 0.")
        return
    expenses.append((date, category, amount))
    save_expenses(expenses)
    print("Expense added and saved.")


def view_expenses(expenses):
    if not expenses:
        print("No expenses recorded yet.")
        return
    print(f"\n{'No.':<5}{'Date':<14}{'Category':<16}{'Amount':>10}")
    print("-" * 45)
    for i, (date, category, amount) in enumerate(expenses, start=1):
        print(f"{i:<5}{date:<14}{category:<16}{amount:>10.2f}")


def category_totals(expenses):
    totals = {}
    for date, category, amount in expenses:
        totals[category] = totals.get(category, 0) + amount
    return totals


def show_category_totals(expenses):
    if not expenses:
        print("No expenses recorded yet.")
        return
    print("\nTotal spent per category:")
    totals = category_totals(expenses)
    for category, total in sorted(totals.items(), key=lambda x: x[1], reverse=True):
        print(f"  {category:<15} Rs. {total:.2f}")


def monthly_summary(expenses):
    month = input("Enter month (YYYY-MM): ").strip()
    try:
        year, mon = map(int, month.split("-"))
        days_in_month = calendar.monthrange(year, mon)[1]
    except (ValueError, calendar.IllegalMonthError):
        print("Invalid month. Use the format YYYY-MM.")
        return
    month_data = [e for e in expenses if e[0].startswith(month)]
    if not month_data:
        print("No expenses found for that month.")
        return
    total = sum(e[2] for e in month_data)
    totals = category_totals(month_data)
    top_category = max(totals, key=totals.get)
    print(f"\n--- Summary for {month} ---")
    print(f"Total spent       : Rs. {total:.2f}")
    print(f"Highest category  : {top_category} (Rs. {totals[top_category]:.2f})")
    print(f"Average per day   : Rs. {total / days_in_month:.2f}")


def load_sample_data():
    expenses = list(SAMPLE_EXPENSES)
    save_expenses(expenses)
    print(f"{len(expenses)} sample expenses loaded and saved.")
    return expenses


def main():
    expenses = load_expenses()
    print(f"Loaded {len(expenses)} saved expenses from {FILE_NAME}.")

    while True:
        print("\n===== EXPENSE TRACKER =====")
        print("1. Add expense")
        print("2. View all expenses")
        print("3. Total spent per category")
        print("4. Monthly summary")
        print("5. Load 15 sample expenses")
        print("6. Exit")
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            show_category_totals(expenses)
        elif choice == "4":
            monthly_summary(expenses)
        elif choice == "5":
            expenses = load_sample_data()
        elif choice == "6":
            save_expenses(expenses)
            print("Data saved. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


main()
