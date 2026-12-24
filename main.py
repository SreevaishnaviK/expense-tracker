import csv
from pathlib import Path


def load_expenses(path):
    """Load expenses from a CSV file and convert amount values to floats."""
    expenses = []
    with open(path, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            row["amount"] = float(row["amount"])
            expenses.append(row)
    return expenses


def total_spent(expenses):
    """Return the sum of all expense amounts."""
    return sum(expense["amount"] for expense in expenses)


def totals_by_category(expenses):
    """Return a dictionary mapping each category to its total spending."""
    totals = {}
    for expense in expenses:
        category = expense["category"]
        totals[category] = totals.get(category, 0.0) + expense["amount"]
    return totals


def biggest_expense(expenses):
    """Return the expense row with the largest amount, or None if empty."""
    if not expenses:
        return None
    return max(expenses, key=lambda expense: expense["amount"])


def totals_by_month(expenses):
    """Return a dictionary mapping YYYY-MM strings to monthly spending totals."""
    totals = {}
    for expense in expenses:
        month = expense["date"][:7]
        totals[month] = totals.get(month, 0.0) + expense["amount"]
    return totals


def show_all(expenses):
    print()
    print(f'{"DATE":<12} {"CATEGORY":<14} {"DESCRIPTION":<24} {"AMOUNT":>10}')
    print("-" * 64)
    for expense in expenses:
        print(
            f'{expense["date"]:<12} '
            f'{expense["category"]:<14} '
            f'{expense["description"]:<24} '
            f'{expense["amount"]:>10.2f}'
        )


def show_category_totals(expenses):
    print()
    print(f'{"CATEGORY":<14} {"TOTAL":>10}')
    print("-" * 26)
    for category, amount in sorted(totals_by_category(expenses).items()):
        print(f'{category:<14} {amount:>10.2f}')


def show_monthly_totals(expenses):
    print()
    print(f'{"MONTH":<12} {"TOTAL":>10}')
    print("-" * 24)
    for month, amount in sorted(totals_by_month(expenses).items()):
        print(f'{month:<12} {amount:>10.2f}')


def main():
    csv_file = Path(__file__).parent / "data" / "expenses.csv"
    expenses = load_expenses(csv_file)

    # Step-by-step checks: print each result before using the menu.
    print("Loaded expenses:")
    print(expenses)
    print(f"Total spent: {total_spent(expenses):.2f}")
    print("Totals by category:")
    print(totals_by_category(expenses))

    while True:
        print("\n===== EXPENSE TRACKER =====")
        print("1) Show all")
        print("2) Totals by category")
        print("3) Biggest expense")
        print("4) Totals by month")
        print("5) Quit")

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            show_all(expenses)
        elif choice == "2":
            show_category_totals(expenses)
        elif choice == "3":
            expense = biggest_expense(expenses)
            if expense is None:
                print("No expenses found.")
            else:
                print(
                    f'Biggest expense: {expense["description"]} '
                    f'({expense["category"]}) - {expense["amount"]:.2f} '
                    f'on {expense["date"]}'
                )
        elif choice == "4":
            show_monthly_totals(expenses)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3, 4, or 5.")


if __name__ == "__main__":
    main()
