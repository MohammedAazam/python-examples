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
    for i in categories:
        print(i)

    ask_category = input("Enter Category name: ").strip().title()
    if ask_category not in categories:
        print("Invalid Category. Defaulting to 'Other'.")
        ask_category = "Other"

    record = {
        "item": item,
        "amount": amount,
        "category": ask_category
    }

    expenses.append(record)

    print(f"Added: {item} - ${amount} - {ask_category}")

add_expense()

# function -> item,amount,catergory