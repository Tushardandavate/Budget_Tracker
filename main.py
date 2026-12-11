import json
from pathlib import Path

filepath = Path(__file__).parent / 'data.json'


# 1. Add Expense
def add_expense(expenses, description, amount):
    expenses.append({
        "description": description,
        "amount": amount
    })
    print(f"Added expense: {description}, Amount: {amount}")


# 2. Calculate Total Expenses
def get_total_expenses(expenses):
    total = 0
    for expense in expenses:
        total += expense['amount']
    return total


# 3. Calculate Remaining Balance
def get_balance(budget, expenses):
    return budget - get_total_expenses(expenses)


# 4. Show Budget Details
def show_budget_details(budget, expenses):
    print("\n========== BUDGET DETAILS ==========")
    print(f"Total Budget: {budget}")
    print("\nExpenses:")

    if not expenses:
        print("No expenses available.")

    for expense in expenses:
        print(f"{expense['description']}: {expense['amount']}")

    print("------------------------------------")
    print(f"Total Spend: {get_total_expenses(expenses)}")
    print(f"Remaining Budget: {get_balance(budget, expenses)}")
    print("====================================")


# 5. Load Budget Data
def load_budget_data(filepath):
    try:
        with open(filepath, 'r') as file:
            data = json.load(file)
            return data['initial_budget'], data['expenses']

    except (FileNotFoundError, json.JSONDecodeError, KeyError):
        return 0, []


# 6. Save Budget Data
def save_budget_data(filepath, initial_budget, expenses):
    data = {
        'initial_budget': initial_budget,
        'expenses': expenses
    }

    with open(filepath, 'w') as file:
        json.dump(data, file, indent=4)

    print("Data saved successfully!")


# 7. Delete Expense
def expense_deletion(expenses):

    if not expenses:
        print("No expenses available to delete!")
        return False

    print("\nYour Expenses:")

    for index, expense in enumerate(expenses, start=1):
        print(f"{index}. {expense['description']} - {expense['amount']}")

    try:
        choice = int(input("\nEnter expense number to delete: "))

    except ValueError:
        print("Please enter a valid number!")
        return False

    if 1 <= choice <= len(expenses):
        deleted_expense = expenses.pop(choice - 1)

        print(f"\nSuccessfully deleted: {deleted_expense['description']}")

        print("\nRemaining Expenses:")

        if not expenses:
            print("No expenses remaining.")
        else:
            for expense in expenses:
                print(f"{expense['description']} - {expense['amount']}")

        return True

    else:
        print("Invalid expense number!")
        return False


# 8. Main Function
def main():

    print("\n========== WELCOME TO BUDGET APP ==========")
    print(f"JSON File Location: {filepath}")

    # Load existing data
    initial_budget, expenses = load_budget_data(filepath)

    # Ask for initial budget if no budget exists
    if initial_budget == 0:
        try:
            initial_budget = float(input("Please enter your initial budget: "))
        except ValueError:
            print("Invalid budget!")
            return

        save_budget_data(filepath, initial_budget, expenses)

    budget = initial_budget

    # Main Menu
    while True:

        print("\n==========================================")
        print("1. Add an expense")
        print("2. Show budget details")
        print("3. Update budget")
        print("4. Delete an expense")
        print("5. Exit")
        print("==========================================")

        choice = input("Enter your choice (1/2/3/4/5): ")

        # Option 1: Add Expense
        if choice == "1":

            description = input("Enter expense description: ")

            try:
                amount = float(input("Enter expense amount: "))

                if amount <= 0:
                    print("Expense amount must be greater than zero!")
                    continue

            except ValueError:
                print("Please enter a valid amount!")
                continue

            add_expense(expenses, description, amount)

            save_budget_data(filepath, budget, expenses)

            print("Expense saved successfully!")

        # Option 2: Show Budget Details
        elif choice == "2":

            show_budget_details(budget, expenses)

        # Option 3: Update Budget
        elif choice == "3":

            try:
                new_budget = float(input("Enter your new budget: "))

                if new_budget < 0:
                    print("Budget cannot be negative!")
                    continue

                budget = new_budget

                save_budget_data(filepath, budget, expenses)

                print("Budget updated successfully!")

            except ValueError:
                print("Please enter a valid budget!")

        # Option 4: Delete Expense
        elif choice == "4":

            deleted = expense_deletion(expenses)

            if deleted:
                save_budget_data(filepath, budget, expenses)
                print("JSON file updated successfully!")

        # Option 5: Exit
        elif choice == "5":

            save_budget_data(filepath, budget, expenses)

            print("Exiting Budget App. Goodbye!")
            break

        else:
            print("Invalid choice! Please try again.")


# Application Entry Point
if __name__ == "__main__":
    main()