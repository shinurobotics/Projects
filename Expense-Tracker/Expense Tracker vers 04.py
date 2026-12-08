from datetime import datetime

expenses = []
monthly_budget = None

while True:
    print("\n--- Expense Tracker ---")
    print("1. Add Expense")
    print("2. View Expenses & Total")
    print("3. Edit Expense")
    print("4. Delete Expense")
    print("5. Search by Category")
    print("6. Monthly Summary")
    print("7. Category-Based Spending Analysis")
    print("8. Set Monthly Budget")
    print("9. View Budget Status")
    print("10. Exit")

    choice = input("Choose (1-10): ").strip()

    # 1. Add new expense
    if choice == "1":
        while True:
            try:
                amount = float(input("Amount (RM): "))
                if amount > 0:
                    break
                else:
                    print("Enter an amount above 0.")
            except ValueError:
                print("Invalid number. Try again.")

        while True:
            category = input("Category (e.g., Food, Transport): ").strip().title()
            if category:
                break
            else:
                print("Category cannot be empty.")

        while True:
            description = input("Description: ").strip()
            if description != " ":
                break
            else:
                print("Description cannot be empty.")

        while True:
            date_input = input("Date DD-MM-YYYY (press Enter for today): ").strip()
            if date_input == "":
                date_str = datetime.today().strftime("%d-%m-%Y")
                break
            try:
                datetime.strptime(date_input, "%d-%m-%Y")
                date_str = date_input
                break
            except ValueError:
                print("Use format DD-MM-YYYY (e.g., 08-12-2026).")

        expenses.append({
            "amount": amount,
            "category": category,
            "description": description,
            "date": date_str
        })
        print("Expense added successfully.")

    # 2. View all expenses and total
    elif choice == "2":
        print("\n--- Your Expenses ---")
        if len(expenses) == 0:
            print("No expenses recorded yet.")
        else:
            total = 0

            for item in expenses:
                print(f"Date: {item['date']} | Category: {item['category']} | Amount: RM{item['amount']:.2f} | Description: {item['description']}")

                total += item["amount"]
            print(f"\nTotal Spent: RM{total:.2f}")

    # 3. Edit an expense
    elif choice == "3":
        if len(expenses) == 0:
            print("No expenses to edit.")
        else:
            print("\n--- Your Expenses ---")

            count = 1

            for item in expenses:
                print(f"{count}. {item['category']} - RM{item['amount']:.2f}")
                count += 1
            try:
                num = int(input("Enter expense number to edit: "))

                if 1 <= num <= len(expenses):
                    item = expenses[num - 1]

                    new_amt = input("New amount (Enter to keep): ").strip()

                    if new_amt:
                        try:
                            val = float(new_amt)
                            if val > 0:
                                item["amount"] = val
                            else:
                                print("Invalid amount. Old amount kept.")
                        except ValueError:
                            print("Invalid number. Old amount kept.")

                    new_cat = input("New category (Enter to keep): ").strip().title()

                    if new_cat:
                        item["category"] = new_cat

                    new_desc = input("New description (Enter to keep): ").strip()

                    if new_desc:
                        item["description"] = new_desc

                    new_date = input("New date DD-MM-YYYY (Enter to keep): ").strip()

                    if new_date:
                        try:
                            datetime.strptime(new_date, "%d-%m-%Y")
                            item["date"] = new_date

                        except ValueError:
                            print("Invalid date. Old date kept.")

                    print("Expense updated successfully.")

                else:
                    print("Invalid expense number.")
            except ValueError:
                print("Please enter a valid number.")

    # 4. Delete an expense
    elif choice == "4":
        if len(expenses) == 0:
            print("No expenses to delete.")
        else:
            print("\n--- Your Expenses ---")

            count = 1

            for item in expenses:
                print(f"{count}. [{item['date']}] {item['category']} - RM{item['amount']:.2f} ({item['description']})")
                count += 1

            try:
                num = int(input("Enter expense number to delete: "))

                if 1 <= num <= len(expenses):
                    removed = expenses.pop(num - 1)

                    print(f"Deleted: {removed['description']} (RM{removed['amount']:.2f})")
                else:
                    print("Invalid expense number.")

            except ValueError:
                print("Please enter a valid number.")

    # 5. Search by category
    elif choice == "5":
        search_cat = input("Search category: ").strip().lower()

        found = []

        for item in expenses:
            if item["category"].lower() == search_cat:
                found.append(item)

        if len(found) == 0:
            print("No matching expenses.")
        else:
            sub_total = 0

            for item in found:
                print(f"[{item['date']}] {item['category']} - RM{item['amount']:.2f} ({item['description']})")

                sub_total += item["amount"]

            print(f"Category Total: RM{sub_total:.2f}")

    # 6. Monthly summary
    elif choice == "6":
        if len(expenses) == 0:
            print("No expenses yet.")
        else:
            monthly = {}

            for item in expenses:
                month = datetime.strptime(item["date"], "%d-%m-%Y").strftime("%B %Y")

                if month in monthly:
                    monthly[month] += item["amount"]
                else:
                    monthly[month] = item["amount"]

            print("\n--- Monthly Summary ---")

            for month in monthly:
                print(f"{month}: RM{monthly[month]:.2f}")

    # 7. Category-based spending analysis
    elif choice == "7":
        if len(expenses) == 0:
            print("No expenses available for analysis.")

        else:
            category_totals = {}
            total_spent = 0

            for item in expenses:
                category = item["category"]

                if category in category_totals:
                    category_totals[category] += item["amount"]
                else:
                    category_totals[category] = item["amount"]

                total_spent += item["amount"]

            print("\n--- Category Spending Analysis ---")

            for category in category_totals:
                amount = category_totals[category]

                percentage = (amount / total_spent) * 100

                print(f"{category}: RM{amount:.2f} ({percentage:.1f}%)")

            print("--------------------------------")
            print(f"Total Spending: RM{total_spent:.2f}")

    # 8. Set monthly budget
    elif choice == "8":
        while True:
            try:
                budget = float(input("Enter your monthly budget (RM): "))

                if budget > 0:
                    monthly_budget = budget
                    print(f"Monthly budget set to RM{monthly_budget:.2f}")
                    break
                else:
                    print("Budget must be above 0.")

            except ValueError:
                print("Invalid number. Try again.")

    # 9. View budget status
    elif choice == "9":
        if monthly_budget is None:
            print("No monthly budget set. Please set your budget first.")

        else:
            current_month = datetime.today().strftime("%m-%Y")

            current_spending = 0

            for item in expenses:
                expense_month = datetime.strptime(item["date"], "%d-%m-%Y").strftime("%m-%Y")

                if expense_month == current_month:
                    current_spending += item["amount"]

            remaining = monthly_budget - current_spending

            percentage = (current_spending / monthly_budget) * 100

            print("\n--- Monthly Budget Status ---")
            print(f"Monthly Budget: RM{monthly_budget:.2f}")
            print(f"Current Spending: RM{current_spending:.2f}")
            print(f"Budget Used: {percentage:.1f}%")

            if remaining > 0:
                print(f"Remaining Budget: RM{remaining:.2f}")
                print("Status: Within Budget.")
            elif remaining == 0:
                print("Remaining Budget: RM0.00")
                print("Status: You have reached your budget.")
            else:
                print(f"Amount Over Budget: RM{abs(remaining):.2f}")
                print("Status: You have exceeded your budget!")

    # 10. Exit
    elif choice == "10":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Enter 1-10.")
