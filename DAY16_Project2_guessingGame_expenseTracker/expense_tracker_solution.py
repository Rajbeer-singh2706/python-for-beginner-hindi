# Day 16: Expense tracker (solution)
expenses = []  # each item is a tuple: (category, amount)

while True:
    print("\n1. Add  2. List  3. Totals  4. Quit")
    choice = input("Choose: ")

    if choice == "1":
        category = input("Category: ")
        amount = float(input("Amount: "))
        if amount > 0:
            expenses.append((category, amount))
            print("Saved.")
        else:
            print("Amount must be more than 0.")
    elif choice == "2":
        if len(expenses) == 0:
            print("No expenses yet.")
        for category, amount in expenses:
            print(f"{category}: {amount:.2f}")
    elif choice == "3":
        totals = {}
        grand_total = 0
        for category, amount in expenses:
            totals[category] = totals.get(category, 0) + amount
            grand_total = grand_total + amount
        for category, total in totals.items():
            print(f"{category}: {total:.2f}")
        print(f"All: {grand_total:.2f}")
    elif choice == "4":
        print("Goodbye.")
        break
    else:
        print("Choose 1, 2, 3 or 4.")
