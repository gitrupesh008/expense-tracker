from storage import load_expenses, save_expenses
from datetime import datetime


class ExpenseTracker:

    def __init__(self):
        self.expenses = load_expenses()

    def add_expense(self, description, amount, category, date=None):

        if date is None:
            date = datetime.today().strftime("%Y-%m-%d")

        expense = {
            "description": description,
            "amount": float(amount),
            "category": category,
            "date": date
        }

        self.expenses.append(expense)
        save_expenses(self.expenses)

    def get_all_expenses(self):
        return self.expenses

    def edit_expense(self, index, description, amount, category, date):

        if 0 <= index < len(self.expenses):
            self.expenses[index] = {
                "description": description,
                "amount": float(amount),
                "category": category,
                "date": date
            }
            save_expenses(self.expenses)
            return True

        return False

    def delete_expense(self, index):

        if 0 <= index < len(self.expenses):
            self.expenses.pop(index)
            save_expenses(self.expenses)
            return True

        return False

    def get_total_spent(self):
        return sum(exp["amount"] for exp in self.expenses)

    def get_spending_by_category(self):

        category_totals = {}

        for exp in self.expenses:
            cat = exp["category"]
            category_totals[cat] = category_totals.get(cat, 0) + exp["amount"]

        return category_totals

    from datetime import datetime

def get_monthly_analytics(self):

    monthly = {}

    for exp in self.expenses:

        date = exp.get("date")

        # If date does not exist, assign today's date
        if not date:
            date = datetime.today().strftime("%Y-%m-%d")

        month = date[:7]

        monthly[month] = monthly.get(month, 0) + exp["amount"]

    return monthly