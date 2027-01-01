class Expense:
    """One expense record."""

    def __init__(self, date, category, description, amount):
        self.date = date.strip()
        self.category = category.strip().title()
        self.description = description.strip()
        self.amount = float(amount)

    def __str__(self):
        return f"{self.date:<12} {self.category:<14} {self.description:<30} {self.amount:>10.2f}"


class ExpenseTracker:
    """Stores expenses and provides operations on them."""

    def __init__(self, expenses=None, skipped_rows=0):
        self.expenses = list(expenses or [])
        self.skipped_rows = skipped_rows

    def total_spent(self):
        return sum(item.amount for item in self.expenses)

    def totals_by_category(self):
        totals = {}
        for item in self.expenses:
            totals[item.category] = totals.get(item.category, 0.0) + item.amount
        return totals

    def biggest_expense(self):
        return max(self.expenses, key=lambda item: item.amount) if self.expenses else None

    def search(self, keyword):
        keyword = keyword.strip().casefold()
        if not keyword:
            return []
        return [item for item in self.expenses if keyword in item.description.casefold()]

    def add_expense(self, expense):
        self.expenses.append(expense)
