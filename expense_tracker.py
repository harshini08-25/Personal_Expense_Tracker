import csv
from datetime import datetime

FILE = "expenses.csv"

FIELDS = ["date", "category", "description", "amount"]

print("PERSONAL EXPENSE TRACKER")
print("------------------------")

def load_expenses():
    try:
        with open(FILE, "r", newline="", encoding="utf-8") as f:
            return list(csv.DictReader(f))

    except FileNotFoundError:
        return []

expenses = load_expenses()
print(expenses)

def save_expense(row):
    try:
        open(FILE).close()

    except FileNotFoundError:
        with open(FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            writer.writeheader()

    with open(FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writerow(row)
        
test_expense = {
    "date": "2026-12-30",
    "category": "Food",
    "description": "Lunch",
    "amount": "120"
}

save_expense(test_expense)

print("Expense saved successfully!")

def add_expense():
    print("\n--- ADD NEW EXPENSE ---")

    date = input("Enter date (YYYY-MM-DD): ")

    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date! Please enter YYYY-MM-DD.")
        return

    category = input("Enter category: ")
    description = input("Enter description: ")

    try:
        amount = float(input("Enter amount: "))

        if amount < 0:
            print("Amount cannot be negative!")
            return

    except ValueError:
        print("Please enter a valid amount!")
        return

    expense = {
        "date": date,
        "category": category,
        "description": description,
        "amount": str(amount)
    }

    save_expense(expense)

    print("Expense added successfully!")
add_expense()

def view_expenses():
    expenses = load_expenses()

    print("\n========== ALL EXPENSES ==========")

    if not expenses:
        print("No expenses found!")
        return

    print(f"{'Date':<15} {'Category':<15} {'Description':<20} {'Amount':>10}")
    print("-" * 65)

    for expense in expenses:
        print(
            f"{expense['date']:<15} "
            f"{expense['category']:<15} "
            f"{expense['description']:<20} "
            f"{expense['amount']:>10}"
        )
view_expenses()

def filter_expenses():
    expenses = load_expenses()

    print("\n========== FILTER EXPENSES ==========")
    print("1. Filter by Category")
    print("2. Filter by Month")

    choice = input("Enter your choice: ")

    filtered = []

    if choice == "1":
        category = input("Enter category: ")

        filtered = [
            expense for expense in expenses
            if expense["category"].lower() == category.lower()
        ]

    elif choice == "2":
        month = input("Enter month (YYYY-MM): ")

        filtered = [
            expense for expense in expenses
            if expense["date"][:7] == month
        ]

    else:
        print("Invalid choice!")
        return

    if not filtered:
        print("No expenses found!")
        return

    print("\nDate        Category       Description          Amount")
    print("-" * 60)

    for expense in filtered:
        print(
            f"{expense['date']:<12}"
            f"{expense['category']:<15}"
            f"{expense['description']:<21}"
            f"{expense['amount']}"
        )
        filter_expenses()
        
        def expense_summary():
            expenses = load_expenses()

    print("\n========== EXPENSE SUMMARY ==========")

    if not expenses:
        print("No expenses available!")
        return

    category_totals = {}

    grand_total = 0

    biggest_expense = 0

    for expense in expenses:

        category = expense["category"]
        amount = float(expense["amount"])

        if category in category_totals:
            category_totals[category] += amount
        else:
            category_totals[category] = amount

        grand_total += amount

        if amount > biggest_expense:
            biggest_expense = amount

    print("\nTotal Spending Per Category:")

    for category, total in category_totals.items():
        print(f"{category}: Rs.{total:.2f}")

    print("\nGrand Total: Rs.", round(grand_total, 2))

    print("Biggest Single Expense: Rs.", round(biggest_expense, 2))
    expense_summary()
    
def main_menu():

    while True:

        print("\n========== PERSONAL EXPENSE TRACKER ==========")

        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Filter Expenses")
        print("4. Expense Summary")
        print("5. Quit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            filter_expenses()

        elif choice == "4":
            expense_summary()

        elif choice == "5":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Please try again.")
main_menu()