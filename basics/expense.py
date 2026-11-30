# expense - travel , food , rent , bills , other

categories = ("Food", "Travel", "Bills", "Rent", "Other")

expenses = [] 

def add_expense():
    item = input("Enter Expense Name: ").strip().title()
    if not item:
        print("Item cannot be Empty!!")
        return
    try:
        amount = float(input("Enter the Amount: "))
        if amount <= 0:
            print("Amount must be greater than Zero")
            return
    except ValueError:
        print("Invalid Input! Please enter a valid Number/Amount")
        return

    print("Select a Category:")
    count = 1
    for i in categories:
        print(f"{count}. {i}")
        count = count + 1   

    ask_category = ""

    choice = int(input("Select the Option (1-5): "))

    if choice == 1:
        ask_category = "Food"
    elif choice == 2:
        ask_category = "Travel"
    elif choice == 3:
        ask_category = "Bills"
    elif choice == 4:
        ask_category = "Rent"
    elif choice == 5:
        ask_category = "Other"
    else:
        print("Enter a Valid Number")       
    

    record = {
        "item": item,
        "amount": amount,
        "category": ask_category
    }

    expenses.append(record)

    print(f"Added: {item} - ${amount} - {ask_category}")

def view_expense():
    if len(expenses) == 0:
        print("No Expense is recorded!!")
        return

    print("----ALL Expenses----")
    for exp in expenses:
        print(f"{exp['item']} | Catergory: {exp['category']} | Amount: {exp['amount']}")

def main():
    while True:
        print("\n Expense Tracker")
        print("1. Add Expense | 2. View Expense | 3. Exit")

        choice = int(input("Select the Option (1-3): "))

        if choice == 1:
            add_expense()
        elif choice == 2:
            view_expense()
        elif choice == 3:
            break
        else:
            print("Enter a Valid Number")

main()