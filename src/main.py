from tracker import ExpenseTracker


def show_menu():

    print("\n==== My Personal Expense Tracker ====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Edit Expense")
    print("4. Delete Expense")
    print("5. Total Spending")
    print("6. Spending by Category")
    print("7. Monthly Analytics")
    print("8. Exit")


def print_table(expenses):

    if not expenses:
        print("No expenses recorded.")
        return

    print("\nID | Date | Description | Amount | Category")
    print("-" * 60)

    for i, exp in enumerate(expenses):
        date = exp.get("date", "N/A")
        print(f"{i} | {date} | {exp['description']} | ₹{exp['amount']} | {exp['category']}")


def main():

    tracker = ExpenseTracker()

    while True:

        show_menu()
        choice = input("Select option: ")

        if choice == "1":

            description = input("Description: ")
            amount = float(input("Amount: "))
            category = input("Category: ")
            date = input("Date (YYYY-MM-DD or Enter for today): ")

            if date == "":
                date = None

            tracker.add_expense(description, amount, category, date)

            print("Expense added successfully")

        elif choice == "2":

            print_table(tracker.get_all_expenses())

        elif choice == "3":

            print_table(tracker.get_all_expenses())

            index = int(input("Enter Expense ID to edit: "))

            description = input("New Description: ")
            amount = float(input("New Amount: "))
            category = input("New Category: ")
            date = input("New Date (YYYY-MM-DD): ")

            if tracker.edit_expense(index, description, amount, category, date):
                print("Expense updated")
            else:
                print("Invalid ID")

        elif choice == "4":

            print_table(tracker.get_all_expenses())

            index = int(input("Enter Expense ID to delete: "))

            if tracker.delete_expense(index):
                print("Expense deleted")
            else:
                print("Invalid ID")

        elif choice == "5":

            total = tracker.get_total_spent()

            print(f"\nTotal Spent: ₹{total}")

        elif choice == "6":

            data = tracker.get_spending_by_category()

            print("\nCategory | Amount")
            print("-" * 25)

            for cat, amt in data.items():
                print(f"{cat} | ₹{amt}")

        elif choice == "7":

            data = tracker.get_monthly_analytics()

            print("\nMonth | Amount")
            print("-" * 25)

            for month, amt in data.items():
                print(f"{month} | ₹{amt}")

        elif choice == "8":

            print("Goodbye 👋")
            break

        else:

            print("Invalid option")


if __name__ == "__main__":
    main()