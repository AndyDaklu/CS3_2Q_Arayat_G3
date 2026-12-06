#Vito Yñigo D. Apostol

from Veniegas import Expense
from Palma import ExpenseTracker
def show_summary(tracker):
    print("\n--- Expenses Made So Far ---")
    items = tracker.getAll()
    if not items:
        print("No expenses recorded yet.")
    else:
        for idx, item in enumerate(items, start=1):
            print(f"{idx}. {item}")
    print("----------------------------")
    print(f"Starting Money : PHP {tracker.budget:,.2f}")
    print(f"Total Spent    : PHP {tracker.get_total_spent():,.2f}")
    print(f"Money Left     : PHP {tracker.get_remaining():,.2f}")
    print("----------------------------")
def show_exit_summary(tracker):
    print("\n========================================")
    print("         FINAL EXPENSE HISTORY          ")
    print("========================================")
    items = tracker.getAll()
    if not items:
        print("No expenses were made this session.")
    else:
        for idx, item in enumerate(items, start=1):
            print(
                f"{idx}. {item} | Date: {item.date} | Paid via: {item.payment_method}"
            )
    total_spent = tracker.get_total_spent()
    remaining = tracker.get_remaining()
    print("----------------------------------------")
    print(f"Starting Budget : PHP {tracker.budget:,.2f}")
    print(f"Total Expenses  : {tracker.count()} item(s)")
    print(f"Total Spent     : PHP {total_spent:,.2f}")
    print(f"Remaining Money : PHP {remaining:,.2f}")
    print("----------------------------------------")
    if tracker.budget > 0:
        percent_spent = (total_spent / tracker.budget) * 100
        if total_spent == 0:
            print("Spending Note: Zero spent! Your savings are completely untouched.")
        elif percent_spent <= 50:
            print(f"Spending Note: Great job! You only used {percent_spent:.1f}% of your budget. Wise spending!")
        elif percent_spent < 90:
            print(f"Spending Note: Heads up—you used {percent_spent:.1f}% of your budget. Keep tracking your needs vs. wants!")
        else:
            print(f"Spending Note: Watch out! You used {percent_spent:.1f}% of your budget—almost out of savings!")
    print("========================================")
    print("Thank you for using Expense Tracker. Goodbye!")
def main():
    while True:
        try:
            starting_money = float(input("Enter your starting budget/savings (e.g. 10000): ").strip())
            if starting_money < 0:
                print("Please enter a non-negative amount.")
                continue
            break
        except ValueError:
            print("Invalid number. Please enter a valid amount.")
    tracker = ExpenseTracker(starting_money)
    while True:
        print("\nChoose an action:")
        print("[1] Add expense")
        print("[2] Get specific expense")
        print("[3] View all expenses & remaining money")
        print("[4] Remove expense")
        print("[5] Count expenses")
        print("[6] Exit")
        choice = input("Enter number (1-6): ").strip()
        if choice == "1":
            title = input("Title: ").strip()
            try:
                amount = float(input("Amount (PHP): ").strip())
                if amount <= 0:
                    print("Amount must be greater than 0.")
                    continue
            except ValueError:
                print("Invalid amount. Please enter numbers only.")
                continue
            category = input("Category: ").strip()
            date = input("Date (YYYY-MM-DD): ").strip()
            payment_method = input("Payment method: ").strip()
            expense = Expense(title, amount, category, date, payment_method)
            if tracker.add(expense):
                print("\nExpense added!")
                show_summary(tracker)
            else:
                print(
                    f"\nWarning: PHP {amount:,.2f} is more than your remaining money/savings "
                    f"(PHP {tracker.get_remaining():,.2f})! Expense was not added."
                )
        elif choice == "2":
            prop = input("Search by property (title, category, date, payment_method): ").strip()
            val = input("Value to find: ").strip()
            found = tracker.getBy(prop, val)
            if found:
                print(
                    f"Found: Title={found.title}, Amount=PHP {found.amount:,.2f}, "
                    f"Category={found.category}, Date={found.date}, "
                    f"Payment Method={found.payment_method}"
                )
            else:
                print("No matching expense found.")
        elif choice == "3":
            show_summary(tracker)
        elif choice == "4":
            prop = input("Remove by property (title, category, date, payment_method): ").strip()
            val = input("Value to remove: ").strip()
            removed = tracker.removeBy(prop, val)
            if removed:
                print(f"Removed expense: {removed}")
                show_summary(tracker)
            else:
                print("No matching expense found to remove.")
        elif choice == "5":
            print(f"Total number of expenses: {tracker.count()}")
        elif choice == "6":
            show_exit_summary(tracker)
            break
        else:
            print("Invalid choice. Please press a number from 1 to 6.")
if __name__ == "__main__":
    main()
