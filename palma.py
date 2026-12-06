class ExpenseTracker:
    def __init__(self, budget=0.0):
        self.budget = float(budget)
        self.expenses = []

    def add(self, expense):
        if expense.amount > self.get_remaining():
            return False
        self.expenses.append(expense)
        return True

    def getBy(self, property_name, value):
        for expense in self.expenses:
            if str(getattr(expense, property_name, "")).lower() == str(value).lower():
                return expense
        return None

    def getAll(self):
        return self.expenses

    def removeBy(self, property_name, value):
        for i, expense in enumerate(self.expenses):
            if str(getattr(expense, property_name, "")).lower() == str(value).lower():
                return self.expenses.pop(i)
        return None

    def count(self):
        return len(self.expenses)

    def get_total_spent(self):
        return sum(expense.amount for expense in self.expenses)

    def get_remaining(self):
        return self.budget - self.get_total_spent()
