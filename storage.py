import csv
import json

from tracker import Expense


def load_expenses(path):

    expenses = []
    skipped_rows = 0

    with open(path, "r", newline="", encoding="utf-8") as file:

        reader = csv.DictReader(file)

        for row in reader:

            try:
                date = row["date"].strip()
                category = row["category"].strip().title()
                description = row["description"].strip()

                if not date or not category or not description:
                    skipped_rows += 1
                    continue

                amount = float(row["amount"].strip())
                expense = Expense(date, category, description, amount)
                expenses.append(expense)

            except (ValueError, AttributeError, TypeError):
                skipped_rows += 1
                continue

    return expenses, skipped_rows


def save_expense(path, expense):

    needs_newline = False

    try:
        with open(path, "rb") as file:
            file.seek(0, 2)

            if file.tell() > 0:
                file.seek(-1, 2)
                needs_newline = file.read(1) not in (b"\n", b"\r")
    except FileNotFoundError:
        pass

    with open(path, "a", newline="", encoding="utf-8") as file:

        if needs_newline:
            file.write("\n")

        writer = csv.writer(file)
        writer.writerow([
            expense.date,
            expense.category,
            expense.description,
            expense.amount
        ])


def export_report(path, tracker):

    biggest = tracker.biggest_expense()

    report = {
        "total_spent": tracker.total_spent(),
        "category_totals": tracker.totals_by_category(),
        "monthly_totals": tracker.totals_by_month(),
        "biggest_expense": {
            "date": biggest.date,
            "category": biggest.category,
            "description": biggest.description,
            "amount": biggest.amount
        } if biggest else None
    }

    with open(path, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    print("\nExpense report exported successfully!")
