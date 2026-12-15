from expense import Expense
import calendar
import datetime


def main():
    print(f"🎯 Running Expense Tracker!")
    expense_file_path = "expenses.csv"

    # Ask for user's budget.
    while True:
        try:
            budget_input = input(
                "Enter your monthly budget (or press Enter for $2000.00 as a base): $"
            ).strip()
            budget = float(budget_input) if budget_input else 2000.00
            if budget <= 0:
                print("Budget must be greater than 0.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a valid number.")

    while True:
        print("\n=== Expense Tracker Menu ===")
        print("1. Add a New Expense")
        print("2. View Spending Summary")
        print("3. View Monthly Report")
        print("4. Exit")

        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            # Step 1: Add expense details and Step 2: Categorize expenses.
            # Get user input for expense.
            expense = get_user_expense()

            # Step 3: Store records in CSV.
            # Write their expense to a file.
            save_expense_to_file(expense, expense_file_path)

        elif choice == "2":
            # Step 4: Generate spending summaries.
            # Read file and summarize expenses.
            summarize_expenses(expense_file_path, budget)

        elif choice == "3":
            # Step 5: Display monthly reports.
            display_monthly_report(expense_file_path, budget)

        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1-4.")


def get_user_expense():
    print(f"\n🎯 Getting User Expense")
    # ==========================================
    # Step 1: Add expense details.
    # ==========================================
    expense_name = input("Enter expense name: ").strip().replace(",", "")
    while not expense_name:
        expense_name = (
            input("Expense name cannot be empty. Enter expense name: ")
            .strip()
            .replace(",", "")
        )

    while True:
        try:
            expense_amount = float(input("Enter expense amount: $").strip())
            if expense_amount <= 0:
                print("Amount must be greater than 0.")
                continue
            break
        except ValueError:
            print("Invalid amount. Please enter a numeric value.")

    # ==========================================
    # Step 2: Categorize expenses.
    # ==========================================
    expense_categories = [
        "🍔 Food",
        "🏡 Home",
        "💼 Work",
        "🎉 Fun",
        "🌠 Misc",
    ]

    while True:
        print("Select a category: ")
        for i, category_name in enumerate(expense_categories):
            print(f"{i + 1}. {category_name}")

        value_range = f"[1 - {len(expense_categories)}]"
        try:
            selected_index = (
                int(input(f"Enter a category number {value_range}: ").strip()) - 1
            )

            if selected_index in range(len(expense_categories)):
                selected_category = expense_categories[selected_index]
                new_expense = Expense(
                    name=expense_name,
                    category=selected_category,
                    amount=expense_amount
                )
                return new_expense
            else:
                print("Invalid category. Please Try again!")
        except ValueError:
            print("Invalid input. Please enter a category number.")


# ==========================================
# Step 3: Store records in CSV.
# ==========================================
def save_expense_to_file(expense: Expense, expense_file_path):
    print(f"Saving User Expense: {expense} to {expense_file_path}")
    with open(expense_file_path, "a", encoding="utf-8") as f:
        f.write(
            f"{expense.date}, {expense.name}, {expense.amount}, {expense.category}\n"
        )


# Helper function to read expenses from the CSV file using standard file handling
def load_expenses_from_file(expense_file_path):
    expenses: list[Expense] = []
    try:
        with open(expense_file_path, "r", encoding="utf-8") as f:
            lines = f.readlines()
            for line in lines:
                stripped_line = line.strip()
                if not stripped_line:
                    continue
                expense_date, expense_name, expense_amount, expense_category = (
                    stripped_line.split(",")
                )
                line_expense = Expense(
                    name=expense_name.strip(),
                    amount=float(expense_amount.strip()),
                    category=expense_category.strip(),
                    date=expense_date.strip()
                )
                expenses.append(line_expense)
    except FileNotFoundError:
        pass
    return expenses


# ==========================================
# Step 4: Generate spending summaries.
# ==========================================
def summarize_expenses(expense_file_path, budget):
    print(f"\n🎯 Summarizing User Expenses")
    expenses = load_expenses_from_file(expense_file_path)

    if not expenses:
        print("No expenses recorded yet.")
        return

    amount_by_category = {}
    for expense in expenses:
        key = expense.category
        if key in amount_by_category:
            amount_by_category[key] += expense.amount
        else:
            amount_by_category[key] = expense.amount

    print("Expenses By Category 📈:")
    for key, amount in amount_by_category.items():
        print(f" {key}: ${amount:.2f}")

    total_spent = sum([expense.amount for expense in expenses])
    print(f"💸 Total spent ${total_spent:.2f}")

    remaining_budget = budget - total_spent
    print(f"✅ Budget Remaining: ${remaining_budget:.2f}")

    # Get the current date
    now = datetime.datetime.now()
    # Get the number of days in the current month
    days_in_month = calendar.monthrange(now.year, now.month)[1]
    # Calculate the remaining number of days in the current month
    remaining_days = max(1, days_in_month - now.day)

    daily_budget = remaining_budget / remaining_days
    print(green(f"👉 Budget Per Day: ${daily_budget:.2f}"))


# ==========================================
# Step 5: Display monthly reports.
# ==========================================
def display_monthly_report(expense_file_path, budget):
    print(f"\n📅 Monthly Expense Report")
    expenses = load_expenses_from_file(expense_file_path)

    if not expenses:
        print("No expenses recorded yet.")
        return

    current_month = datetime.date.today().strftime("%Y-%m")
    target_month = input(
        f"Enter month (YYYY-MM) or press Enter for current [{current_month}]: "
    ).strip()
    if not target_month:
        target_month = current_month

    monthly_expenses = [
        exp for exp in expenses if exp.date.startswith(target_month)
    ]

    if not monthly_expenses:
        print(f"No expenses found for {target_month}.")
        return

    print(f"\n--- Expenses for {target_month} ---")
    for exp in monthly_expenses:
        print(f" [{exp.date}] {exp.name} ({exp.category}): ${exp.amount:.2f}")

    monthly_by_category = {}
    for exp in monthly_expenses:
        monthly_by_category[exp.category] = (
            monthly_by_category.get(exp.category, 0.0) + exp.amount
        )

    print(f"\nMonthly Category Breakdown:")
    for category, amount in monthly_by_category.items():
        print(f" {category}: ${amount:.2f}")

    monthly_total = sum([exp.amount for exp in monthly_expenses])
    monthly_remaining = budget - monthly_total
    print(f"\n💸 Total Spent in {target_month}: ${monthly_total:.2f}")
    print(green(f"✅ Monthly Budget Remaining: ${monthly_remaining:.2f}"))


def green(text):
    return f"\033[92m{text}\033[0m"


if __name__ == "__main__":
    main()
