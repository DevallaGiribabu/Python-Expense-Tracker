from pathlib import Path

from storage import export_report, load_expenses, save_expense
from tracker import Expense, ExpenseTracker

DATA_FILE = Path(__file__).resolve().parent / "data" / "expenses.csv"
REPORT_FILE = Path(__file__).resolve().parent / "report.json"


def add_new_expense(tracker):

    print("\n========== ADD NEW EXPENSE ==========")

    try:
        date = input("Enter date (YYYY-MM-DD): ").strip()
        category = input("Enter category: ").strip().title()
        description = input("Enter description: ").strip()
        amount = float(input("Enter amount: ").strip())

        if not date or not category or not description:
            print("Error: All fields are required.")
            return

        if amount <= 0:
            print("Error: Amount must be greater than zero.")
            return

        expense = Expense(date, category, description, amount)
        save_expense(DATA_FILE, expense)
        tracker.add_expense(expense)

        print("\nExpense added successfully!")

    except ValueError:
        print("\nInvalid amount! Please enter a valid number.")


def search_expense(tracker):

    print("\n========== SEARCH EXPENSES ==========")

    keyword = input("Enter description to search: ").strip()

    if not keyword:
        print("Please enter a search keyword.")
        return

    results = tracker.search_expenses(keyword)

    if results:

        print("\n========== SEARCH RESULTS ==========")
        print(f"{'Date':<15} {'Category':<15} {'Description':<22} {'Amount':>10}")
        print("-" * 65)

        for expense in results:
            print(expense)

        print(f"\n{len(results)} matching expenses found.")

    else:
        print("\nNo matching expenses found.")


def monthly_budget(tracker):

    print("\n========== MONTHLY BUDGET ==========")

    month = input("Enter month (YYYY-MM): ").strip()

    try:
        budget = float(input("Enter monthly budget: ").strip())
    except ValueError:
        print("Invalid budget! Enter a valid number.")
        return

    if budget <= 0:
        print("Budget must be greater than zero.")
        return

    result = tracker.check_monthly_budget(month, budget)

    print("\n========== BUDGET SUMMARY ==========")
    print(f"Month          : {result['month']}")
    print(f"Monthly Budget : Rs. {result['budget']:.2f}")
    print(f"Total Spending : Rs. {result['spent']:.2f}")
    print(f"Remaining      : Rs. {result['remaining']:.2f}")

    status = "Budget Exceeded!" if result["exceeded"] else "Within Budget!"
    symbol = "⚠️" if result["exceeded"] else "✅"
    status_line = f"Status: {status} {symbol}"

    try:
        status_line.encode(sys.stdout.encoding or "utf-8")
    except UnicodeEncodeError:
        status_line = f"Status: {status}"

    print(f"\n{status_line}")


def main():

    tracker = ExpenseTracker()
    expenses, skipped = load_expenses(DATA_FILE)

    for expense in expenses:
        tracker.add_expense(expense)

    print(f"Loaded {len(expenses)} expenses.")
    print(f"Skipped {skipped} invalid records.")

    while True:

        print("\n========================================")
        print("          PYTHON EXPENSE TRACKER")
        print("========================================")

        print("1. Show All Expenses")
        print("2. Totals by Category")
        print("3. Biggest Expense")
        print("4. Monthly Expense Summary")
        print("5. Add New Expense")
        print("6. Search Expenses")
        print("7. Export JSON Report")
        print("8. Monthly Budget")
        print("9. Quit")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            print("\n----------- ALL EXPENSES -----------")
            print(f"{'Date':<15} {'Category':<15} {'Description':<22} {'Amount':>10}")
            print("-" * 65)

            for expense in tracker.expenses:
                print(expense)

        elif choice == "2":

            print("\n-------- TOTALS BY CATEGORY --------")

            for category, amount in tracker.totals_by_category().items():
                print(f"{category:<20} Rs. {amount:>10.2f}")

            print("-" * 35)
            print(f"{'Overall Total':<20} Rs. {tracker.total_spent():>10.2f}")

        elif choice == "3":

            result = tracker.biggest_expense()

            if result:
                print("\n-------- BIGGEST EXPENSE --------")
                print(f"Date        : {result.date}")
                print(f"Category    : {result.category}")
                print(f"Description : {result.description}")
                print(f"Amount      : Rs. {result.amount:.2f}")
            else:
                print("No expenses found.")

        elif choice == "4":

            print("\n-------- MONTHLY EXPENSE SUMMARY --------")

            for month, amount in tracker.totals_by_month().items():
                print(f"{month:<15} Rs. {amount:>10.2f}")

        elif choice == "5":
            add_new_expense(tracker)

        elif choice == "6":
            search_expense(tracker)

        elif choice == "7":
            export_report(REPORT_FILE, tracker)

        elif choice == "8":
            monthly_budget(tracker)

        elif choice == "9":
            print("\nThank you for using Expense Tracker!")
            print("Goodbye!")
            break

        else:
            print("\nInvalid choice! Please select 1 through 9.")


if __name__ == "__main__":
    main()
