from datetime import date
from pathlib import Path

from storage import append_expense, export_report, load_expenses
from tracker import Expense, ExpenseTracker

PROJECT_DIR = Path(__file__).resolve().parent
CSV_PATH = PROJECT_DIR / "data" / "expenses.csv"
REPORT_PATH = PROJECT_DIR / "report.json"


def print_expenses(expenses):
    if not expenses:
        print("No expenses found.")
        return
    print(f"{'DATE':<12} {'CATEGORY':<14} {'DESCRIPTION':<30} {'AMOUNT':>10}")
    print("-" * 72)
    for expense in expenses:
        print(expense)


def ask_amount():
    while True:
        try:
            amount = float(input("Amount: ").strip())
            if amount < 0:
                print("Amount cannot be negative. Try again.")
                continue
            return amount
        except ValueError:
            print("Please enter a valid number, for example 125.50.")


def main():
    expenses, skipped = load_expenses(CSV_PATH)
    tracker = ExpenseTracker(expenses, skipped)
    print(f"Loaded {len(tracker.expenses)} expenses. Skipped {skipped} invalid row(s).")

    while True:
        print("\n===== EXPENSE TRACKER =====")
        print("1) Show all\n2) Total spent\n3) Totals by category")
        print("4) Biggest expense\n5) Add expense\n6) Search")
        print("7) Export report\n8) Quit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            print_expenses(tracker.expenses)
        elif choice == "2":
            print(f"Total spent: {tracker.total_spent():.2f}")
        elif choice == "3":
            for category, amount in sorted(tracker.totals_by_category().items()):
                print(f"{category:<14} {amount:>10.2f}")
        elif choice == "4":
            biggest = tracker.biggest_expense()
            print(biggest if biggest else "No expenses available.")
        elif choice == "5":
            expense_date = input(f"Date (YYYY-MM-DD) [{date.today().isoformat()}]: ").strip() or date.today().isoformat()
            category = input("Category: ").strip()
            description = input("Description: ").strip()
            if not category or not description:
                print("Category and description cannot be blank.")
                continue
            expense = Expense(expense_date, category, description, ask_amount())
            append_expense(CSV_PATH, expense)
            tracker.add_expense(expense)
            print("Expense added and saved.")
        elif choice == "6":
            matches = tracker.search(input("Search description for: "))
            print(f"Found {len(matches)} match(es).")
            print_expenses(matches)
        elif choice == "7":
            export_report(REPORT_PATH, tracker.totals_by_category())
            print(f"Report exported to {REPORT_PATH.name}.")
        elif choice == "8":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1-8.")


if __name__ == "__main__":
    main()
