class Expense:

    def __init__(self, date, category, description, amount):

        self.date = date
        self.category = category
        self.description = description
        self.amount = float(amount)

    def __str__(self):

        return (
            f"{self.date:<15}"
            f"{self.category:<15}"
            f"{self.description:<22}"
            f"{self.amount:>10.2f}"
        )


class ExpenseTracker:

    def __init__(self):
        self.expenses = []

    def add_expense(self, expense):
        self.expenses.append(expense)

    def total_spent(self):
        total = 0

        for expense in self.expenses:
            total += expense.amount

        return total

    def totals_by_category(self):
        totals = {}

        for expense in self.expenses:
            category = expense.category
            amount = expense.amount
            totals[category] = totals.get(category, 0) + amount

        return totals

    def biggest_expense(self):

        if not self.expenses:
            return None

        return max(self.expenses, key=lambda expense: expense.amount)

    def totals_by_month(self):
        monthly_totals = {}

        for expense in self.expenses:
            month = expense.date[:7]
            amount = expense.amount
            monthly_totals[month] = monthly_totals.get(month, 0) + amount

        return monthly_totals

    def search_expenses(self, keyword):
        results = []
        keyword = keyword.strip().lower()

        for expense in self.expenses:
            if keyword in expense.description.lower():
                results.append(expense)

        return results

    def check_monthly_budget(self, month, budget):
        monthly_totals = self.totals_by_month()
        spent = monthly_totals.get(month, 0)
        remaining = budget - spent

        return {
            "month": month,
            "budget": budget,
            "spent": spent,
            "remaining": remaining,
            "exceeded": spent > budget
        }
