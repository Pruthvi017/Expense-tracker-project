

expenses = []

def add_expense():
    print("\n-------- To Add Expense--------\n")
    try:
        amount = float(input("Enter the expense amount (in Rs.): "))
        if amount <= 0:
            print("Amount must be greater than zero.\n")
            return
        
    except ValueError:
        print("Invalid input. Please enter a valid number.\n")
        return

    category = input("Enter the expense category: ")
    description = input("Enter the expense description: ")

    if not category or not description:
        print("Category and description cannot be empty.\n")
        return

    new_expense = {
        'amount': amount,
        'category': category,
        'description': description
    }

    expenses.append(new_expense)
    print("Expense added successfully!\n")

def view_expenses():
    print("\n-------- View Expenses--------\n")
    if not expenses:
        print("No expenses recorded yet.\n")
        return

    print("--------Expenditure Report--------\n")
    total = 0
    for index, expense in enumerate(expenses):
        print(f"Expense {index + 1}:")
        print(f"Amount: {expense['amount']} Rs.")
        print(f"Category: {expense['category']}")
        print(f"Description: {expense['description']}\n")
        total = calculate_total_expenses()

    print(f"Total expenses: {total} Rs.\n")

def calculate_total_expenses():
    print("\n-------- Total Expenses--------\n")
    total = sum(expense['amount'] for expense in expenses)
    return total


def main():

    print("--------------------------------------------")
    print("   Welcome to the Expense Tracker App!  ")
    print("--------------------------------------------")

    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expenses")
    print("4. Exit\n")

    while True:
        choice = input("Please select an option between (1-4): ")

        if choice == '1':
            add_expense()
        elif choice == '2':
            view_expenses()        
        elif choice == '3':
            total = calculate_total_expenses()
            print(f"Total expenses: {total}Rs.\n")
        elif choice == '4':
            print("Exiting the Expense Tracker App. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.\n")        

if __name__ == "__main__":
    main()            