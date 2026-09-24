import re
import json


def add_expense(expenses):
    while True:
        category = input("Enter category: ").strip().capitalize()
        if category == "":
            print("Category cannot be empty. Please enter a category.")
        else:
            break
    while True:
        description = input("Enter description: ").strip().capitalize()
        if description == "":
            print("Description cannot be empty. Please enter a description.")
        else:
            break
    while True:
        amount_input = input("Enter amount: ").strip()
        if not re.fullmatch(r"\d+(\.\d+)?", amount_input):
            print("Invalid amount! Please enter a valid number.")
            continue
        amount = float(amount_input)
        if amount <= 0:
            print("Invalid amount! Please enter an amount greater than 0.")
            continue
        break
    expense = {
        "category": category,
        "description": description,
        "amount": amount
    }
    expenses.append(expense)
    print("Expense successfully added!")
    return True

def view_expenses(expenses):
    if not expenses:
        print("The expense list is empty.")
        return
    print(f"\033[1m{'ID':<6} {'Category':<20} {'Description':<20} {'Amount (₦)':<12}\033[0m")
    total = 0
    for index, expense in enumerate(expenses, start=1):
        print(f"{index:<6} {expense['category']:<20} {expense['description']:<20} ₦{expense['amount']:>12,.2f}")
        total += expense["amount"]
    print(f"\n\033[1mTotal Expense: ₦{total:,.2f}\033[0m")

def delete_expense(expenses):
    if not expenses:
        print("The expense list is empty.")
        return False
    print("\n\033[1mExpenses\033[0m")
    print(f"\033[1m{'ID':<6} {'Category':<20} {'Description':<20} {'Amount (₦)':<12}\033[0m")
    for index, expense in enumerate(expenses, start=1):
        print(f"{index:<6} {expense['category']:<20} {expense['description']:<20} ₦{expense['amount']:>12,.2f}")
    while True:
        try:
            number = int(input("Enter the ID of the expense you want to delete: "))
        except ValueError:
            print("Invalid input! Please enter a valid number.")
            continue
        if number < 1 or number > len(expenses):
            print(f"Invalid ID! Please enter a number between 1 and {len(expenses)}.")
            continue
        index = number - 1
        deleted_expense = expenses.pop(index)
        print("Expense successfully deleted!")
        return index, deleted_expense

def view_by_category(expenses):
    if not expenses:
        print("The expense list is empty.")
        return
    categories = sorted({expense["category"] for expense in expenses})
    print("\nChoose a category:")
    for index, category in enumerate(categories, start=1):
        print(f"[{index}] {category}")
    while True:
        try:
            choice = int(input("Enter category number: "))
        except ValueError:
            print("Invalid input! Please enter a valid number.")
            continue
        if choice < 1 or choice > len(categories):
            print(f"Invalid number! Please enter a number between 1 and {len(categories)}.")
            continue
        selected_category = categories[choice - 1]
        break
    print(f"\n\033[1mExpenses in {selected_category}\033[0m")
    print(f"\033[1m{'ID':<6} {'Category':<20} {'Description':<20} {'Amount (₦)':<12}\033[0m")
    total = 0
    for index, expense in enumerate(expenses, start=1):
        if expense["category"] == selected_category:
            print(f"{index:<6} {expense['category']:<20} {expense['description']:<20} ₦{expense['amount']:>12,.2f}")
            total += expense["amount"]
    print(f"\n\033[1mTotal Expense: ₦{total:,.2f}\033[0m")

def filter_expense(expenses):
    if not expenses:
        print("The expense list is empty.")
        return
    categories = sorted({expense["category"] for expense in expenses})
    print("\nChoose a category:")
    for index, category in enumerate(categories, start=1):
        print(f"[{index}] {category}")
    while True:
        try:
            choice = int(input("Enter category number: "))
        except ValueError:
            print("Invalid input! Please enter a valid number.")
            continue
        if choice < 1 or choice > len(categories):
            print(f"Invalid number! Please enter a number between 1 and {len(categories)}.")
            continue
        selected_category = categories[choice - 1]
        break
    print(f"\n\033[1m{'ID':<6} {'Category':<20} {'Description':<20} {'Amount (₦)':<12}\033[0m")
    total = 0
    for index, expense in enumerate(expenses, start=1):
        if expense["category"] == selected_category:
            print(f"{index:<6} {expense['category']:<20} {expense['description']:<20} ₦{expense['amount']:>12,.2f}")
            total += expense["amount"]
    print(f"\n\033[1mTotal Expense: ₦{total:,.2f}\033[0m")

def save_expenses(expenses):
    try:
        with open("expenses.json", "w") as file:
            json.dump(expenses, file, indent=4)
    except PermissionError:
        print("Permission denied! The expenses could not be saved.")
        return False
    except OSError:
        print("Error saving expenses! Please try again.")
        return False
    return True

def load_expenses():
    try:
        with open("expenses.json", "r") as file:
            expenses = json.load(file)
        if not isinstance(expenses, list):
            print("Invalid data format! Starting with an empty expense list.")
            return []
        valid_expenses = []
        invalid_items = False
        data_cleaned = False
        for expense in expenses:
            if not isinstance(expense, dict):
                invalid_items = True
                continue
            if not ("category" in expense and "description" in expense and "amount" in expense):
                invalid_items = True
                continue
            if not isinstance(expense["amount"], (int, float)):
                invalid_items = True
                continue
            if isinstance(expense["amount"], bool):
                invalid_items = True
                continue
            if expense["amount"] <= 0:
                invalid_items = True
                continue
            if (not isinstance(expense["category"], str) or not expense["category"].strip()):
                invalid_items = True
                continue
            if (not isinstance(expense["description"], str) or not expense["description"].strip()):
                invalid_items = True
                continue
            clean_category = expense["category"].strip()
            clean_description = expense["description"].strip()
            if clean_category != expense["category"]:
                data_cleaned = True
            if clean_description != expense["description"]:
                data_cleaned = True
            expense["category"] = clean_category
            expense["description"] = clean_description
            valid_expenses.append(expense)
        if invalid_items or data_cleaned:
            cleaned = save_expenses(valid_expenses)
            if cleaned:
                if invalid_items:
                    print("Invalid expense data found and removed.")
                elif data_cleaned:
                    print("Expense data was cleaned and saved.")
        return valid_expenses
    except FileNotFoundError:
        print("No expense file found. Starting with an empty expense list.")
        return []
    except PermissionError:
        print("Permission denied! The expenses could not be read.")
        return []
    except json.JSONDecodeError:
        print("Invalid JSON data! Starting with an empty expense list.")
        return []
    except OSError:
        print("Error loading expenses! Please try again.")
        return []
# add category that is not standard to others