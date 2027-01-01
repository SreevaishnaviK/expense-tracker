import csv
import json
from pathlib import Path

from tracker import Expense


def load_expenses(path):
    """Load valid CSV rows and return (expenses, skipped_count)."""
    expenses, skipped = [], 0
    path = Path(path)
    if not path.exists():
        return expenses, skipped

    with path.open("r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        required = {"date", "category", "description", "amount"}
        if not reader.fieldnames or not required.issubset({h.strip().lower() for h in reader.fieldnames}):
            raise ValueError("CSV must contain date, category, description and amount columns.")
        headers = {h.strip().lower(): h for h in reader.fieldnames}
        for row in reader:
            try:
                expense_date = (row.get(headers["date"]) or "").strip()
                category = (row.get(headers["category"]) or "").strip()
                description = (row.get(headers["description"]) or "").strip()
                raw_amount = (row.get(headers["amount"]) or "").strip()
                if not expense_date or not category or not raw_amount:
                    raise ValueError("Required field is blank")
                amount = float(raw_amount)
                if amount < 0:
                    raise ValueError("Negative amount")
                expenses.append(Expense(expense_date, category, description, amount))
            except (ValueError, TypeError):
                skipped += 1
    return expenses, skipped


def append_expense(path, expense):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    needs_header = not path.exists() or path.stat().st_size == 0
    with path.open("a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        if needs_header:
            writer.writerow(["date", "category", "description", "amount"])
        writer.writerow([expense.date, expense.category, expense.description, f"{expense.amount:.2f}"])


def export_report(path, category_totals):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as file:
        json.dump(category_totals, file, indent=4, sort_keys=True)
