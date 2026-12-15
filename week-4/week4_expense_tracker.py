"""
Week 4 Mini Project: Personal Expense Tracker
Stores expenses in a CSV file and calculates category and monthly summaries.
"""

import csv
import os
from datetime import datetime

FILE_NAME = "expenses.csv"
COLUMNS = ["date", "category", "amount"]


def create_sample_data():
    """Pre-load 15 sample expenses if the CSV file does not exist yet."""
    if os.path.exists(FILE_NAME):
        return

    sample_entries = [
        {"date": "2026-12-01", "category": "Food", "amount": 220.0},
        {"date": "2026-12-02", "category": "Transport", "amount": 110.0},
        {"date": "2026-12-03", "category": "Books", "amount": 450.0},
        {"date": "2026-12-04", "category": "Food", "amount": 185.0},
        {"date": "2026-12-05", "category": "Utilities", "amount": 600.0},
        {"date": "2026-12-06", "category": "Entertainment", "amount": 300.0},
        {"date": "2026-12-07", "category": "Food", "amount": 210.0},
        {"date": "2026-12-08", "category": "Transport", "amount": 95.0},
        {"date": "2026-12-09", "category": "Groceries", "amount": 540.0},
        {"date": "2026-12-10", "category": "Food", "amount": 165.0},
        {"date": "2026-12-11", "category": "Health", "amount": 380.0},
        {"date": "2026-12-12", "category": "Groceries", "amount": 320.0},
        {"date": "2026-12-13", "category": "Transport", "amount": 140.0},
        {"date": "2026-12-14", "category": "Entertainment", "amount": 260.0},
        {"date": "2026-12-15", "category": "Food", "amount": 230.0},
    ]

    with open(FILE_NAME, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(sample_entries)


def load_expenses():
    """Read all saved expense records from expenses.csv."""
    expenses = []
    if not os.path.exists(FILE_NAME):
        return expenses

    with open(FILE_NAME, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            expenses.append({
                "date": row["date"],
                "category": row["category"],
                "amount": float(row["amount"]),
            })
    return expenses


def add_expense():
    """Ask the user for expense details and append them to expenses.csv."""
    date_str = input("Enter date (YYYY-MM-DD) or press Enter for today: ")
    date_str = date_str.strip()
    if not date_str:
        date_str = datetime.now().strftime("%Y-%m-%d")

    category = input("Enter category (Food, Transport, Books, etc.): ").strip()
    if not category:
        print("Category cannot be empty. Expense not saved.")
        return

    try:
        amount = float(input("Enter amount (Rs.): "))
        if amount <= 0:
            print("Amount must be greater than zero.")
            return
    except ValueError:
        print("Invalid input. Please enter a valid number for amount.")
        return

    file_exists = os.path.exists(FILE_NAME)
    with open(FILE_NAME, mode="a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=COLUMNS)
        if not file_exists:
            writer.writeheader()
        writer.writerow({
            "date": date_str,
            "category": category.title(),
            "amount": amount,
        })

    print(f"Expense saved: {date_str} | {category.title()} | Rs. {amount:.2f}")


def view_all_expenses(expenses):
    """Print every saved expense in a clean table."""
    if not expenses:
        print("No expenses found.")
        return

    print("\n--- ALL SAVED EXPENSES ---")
    print(f"{'No.':<5}{'Date':<14}{'Category':<18}{'Amount (Rs.)':>12}")
    print("-" * 49)
    for index, item in enumerate(expenses, start=1):
        print(
            f"{index:<5}{item['date']:<14}"
            f"{item['category']:<18}{item['amount']:>12.2f}"
        )


def view_category_totals(expenses):
    """Calculate and display total spending grouped by category."""
    totals = {}
    for item in expenses:
        cat = item["category"]
        totals[cat] = totals.get(cat, 0.0) + item["amount"]

    print("\n--- TOTAL SPENT PER CATEGORY ---")
    for cat, total in sorted(totals.items(), key=lambda x: x[1], reverse=True):
        print(f"{cat:<18}: Rs. {total:.2f}")
    return totals


def view_monthly_summary(expenses):
    """Print total spent, highest category, and daily average."""
    if not expenses:
        print("No expenses available to summarize.")
        return

    total_spent = sum(item["amount"] for item in expenses)
    totals = view_category_totals(expenses)
    highest_category = max(totals, key=totals.get)
    highest_amount = totals[highest_category]

    unique_days = len({item["date"] for item in expenses})
    average_per_day = total_spent / unique_days

    print("\n--- MONTHLY SUMMARY ---")
    print(f"Total Entries     : {len(expenses)}")
    print(f"Total Spent       : Rs. {total_spent:.2f}")
    print(f"Highest Category  : {highest_category} (Rs. {highest_amount:.2f})")
    print(f"Average Per Day   : Rs. {average_per_day:.2f} ({unique_days} days)")


def main():
    """Run the interactive menu loop for the Expense Tracker."""
    create_sample_data()
    while True:
        expenses = load_expenses()
        print("\n=== PERSONAL EXPENSE TRACKER ===")
        print("1. Add New Expense")
        print("2. View All Expenses")
        print("3. View Total Per Category")
        print("4. View Monthly Summary")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()
        if choice == "1":
            add_expense()
        elif choice == "2":
            view_all_expenses(expenses)
        elif choice == "3":
            view_category_totals(expenses)
        elif choice == "4":
            view_monthly_summary(expenses)
        elif choice == "5":
            print("All data saved to expenses.csv. Exiting program.")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 5.")


if __name__ == "__main__":
    main()