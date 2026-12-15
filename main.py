import csv
def total_spent(expenses):
    total = 0
    for expense in expenses:
        total += expense["amount"]
    return total


def totals_by_category(expenses):
    totals = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]
        totals[category] = totals.get(category, 0) + amount

    return totals


def load_expenses(path):
    expenses = []

    with open(path, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            row["amount"] = float(row["amount"])
            expenses.append(row)

    return expenses
def biggest_expense(expenses):

    if not expenses:
        return None

    biggest = expenses[0]

    for expense in expenses:
        if expense["amount"] > biggest["amount"]:
            biggest = expense

    return biggest


def totals_by_month(expenses):

    monthly_totals = {}

    for expense in expenses:

        month = expense["date"][:7]
        amount = expense["amount"]

        monthly_totals[month] = monthly_totals.get(month, 0) + amount

    return monthly_totals


def main():

    expenses = load_expenses("data/expenses.csv")

    while True:

        print("\n========================================")
        print("          PYTHON EXPENSE TRACKER")
        print("========================================")

        print("1. Show All Expenses")
        print("2. Totals by Category")
        print("3. Biggest Expense")
        print("4. Monthly Expense Summary")
        print("5. Quit")

        choice = input("\nEnter your choice: ")

        
        if choice == "1":

            print("\n----------- ALL EXPENSES -----------")

            print(f"{'Date':<15} {'Category':<15} {'Description':<22} {'Amount':>10}")

            print("-" * 65)

            for expense in expenses:

                print(
                    f"{expense['date']:<15}"
                    f"{expense['category']:<15}"
                    f"{expense['description']:<22}"
                    f"{expense['amount']:>10.2f}"
                )


        elif choice == "2":

            print("\n-------- TOTALS BY CATEGORY --------")

            category_totals = totals_by_category(expenses)

            for category, amount in category_totals.items():

                print(f"{category:<20} Rs. {amount:>10.2f}")

            print("-" * 35)
            print(f"{'Overall Total':<20} Rs. {total_spent(expenses):>10.2f}")

        
        elif choice == "3":

            result = biggest_expense(expenses)

            if result:
                print("\n-------- BIGGEST EXPENSE --------")
                print(f"Date        : {result['date']}")
                print(f"Category    : {result['category']}")
                print(f"Description : {result['description']}")
                print(f"Amount      : Rs. {result['amount']:.2f}")

            else:
                print("No expenses found.")

        
        elif choice == "4":

            print("\n-------- MONTHLY EXPENSE SUMMARY --------")

            monthly_totals = totals_by_month(expenses)

            for month, amount in monthly_totals.items():

                print(f"{month:<15} Rs. {amount:>10.2f}")

        elif choice == "5":
            print("\nThank you for using Expense Tracker!")
            print("Goodbye!")
            break

        else:

            print("\nInvalid choice! Please select 1, 2, 3, 4 or 5.")
if __name__ == "__main__":
    main()