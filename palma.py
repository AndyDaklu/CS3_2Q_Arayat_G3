class ExpenseTracker:
    def __init__(self, budget=0.0):
        self.budget = float(budget)
        self.expenses = []

    def add(self, expense):
        if expense.amount > self.get_remaining():
            return False
        self.expenses.append(expense)
        return True

   
