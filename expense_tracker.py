# Student Expense Tracker by Oyebola Kanyinsola
# Helps students track food, transport and other daily expenses

expenses = []

print("Welcome to Student Expense Tracker")

while True:
    print("\n1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total Spent")
    print("4. Exit")

    choice = input("Choose an option (1-4): ")

    if choice == "1":
        item = input("What did you spend on? e.g Food, Transport: ")
        amount = float(input("How much? N: "))
        expenses.append((item, amount))
        print(f"Added: {item} - N{amount}")

    elif choice == "2":
        if not expenses:
            print("No expenses yet.")
        else:
            for item, amount in expenses:
                print(f"{item} - N{amount}")

    elif choice == "3":
        total = sum(amount for item, amount in expenses)
        print(f"Total Spent: N{total}")

    elif choice == "4":
        print("Thank you! Keep tracking your money.")
        break

    else:
        print("Invalid choice, try again.")
