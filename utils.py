import json
import os
import tempfile
from pathlib import Path
from decimal import Decimal, InvalidOperation

EXPENSES_FILE = Path(__file__).resolve().parent / "expenses.json"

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
        try:
            amount = Decimal(input("Enter amount: ").strip())

            if not amount.is_finite() or amount <= 0:
                print("Amount must be a valid number greater than zero.")
                continue

            break

        except InvalidOperation:
            print("Invalid amount! Please enter a valid number.")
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
    total = Decimal("0")
    for index, expense in enumerate(expenses, start=1):
        print(f"{index:<6} {expense['category']:<20} {expense['description']:<20} {f'₦{expense["amount"]:,.2f}':>15}")
        total += expense["amount"]
    print(f"\n\033[1mTotal Expense: ₦{total:,.2f}\033[0m")

def delete_expense(expenses):
    if not expenses:
        print("The expense list is empty.")
        return False
    print("\n\033[1mExpenses\033[0m")
    print(f"\033[1m{'ID':<6} {'Category':<20} {'Description':<20} {'Amount (₦)':<12}\033[0m")
    for index, expense in enumerate(expenses, start=1):
        print(f"{index:<6} {expense['category']:<20} {expense['description']:<20} {f'₦{expense["amount"]:,.2f}':>15}")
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

def select_category(expenses):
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

        return categories[choice - 1]

def view_by_category(expenses):
    if not expenses:
        print("The expense list is empty.")
        return

    category_totals = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        category_totals[category] = (
            category_totals.get(category, Decimal("0")) + amount
        )

    print("\n===== EXPENSE SUMMARY BY CATEGORY =====")
    print(f"{'Category':<20}{'Total Amount':>18}")
    print("-" * 38)

    grand_total = Decimal("0")

    for category, total in sorted(category_totals.items()):
        print(f"{category:<20}{f'₦{total:,.2f}':>15}")
        grand_total += total

    print("-" * 38)
    print(f"{'Grand Total:':<20}{f'₦{grand_total:,.2f}':>15}")

def filter_expense(expenses):
    if not expenses:
        print("The expense list is empty.")
        return

    selected_category = select_category(expenses)

    print(f"\n===== EXPENSES IN {selected_category.upper()} =====")
    print(
        f"{'ID':<6}"
        f"{'Category':<20}"
        f"{'Description':<20}"
        f"{'Amount':>12}"
    )

    total = Decimal("0")

    for index, expense in enumerate(expenses, start=1):
        if expense["category"] == selected_category:
            formatted_amount = f"₦{expense['amount']:,.2f}"

            print(
                f"{index:<6}"
                f"{expense['category']:<20}"
                f"{expense['description']:<20}"
                f"{formatted_amount:>15}"
            )

            total += expense["amount"]

    print("-" * 61)
    print(f"{'Total:':<46}{f'₦{total:,.2f}':>15}")


def save_expenses(expenses):
    file_path = EXPENSES_FILE
    temp_path = None

    try:
        expenses_to_save = [
            {
                **expense,
                "amount": str(expense["amount"])
            }
            for expense in expenses
        ]

        directory = os.path.dirname(os.path.abspath(file_path))

        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            dir=directory,
            suffix=".tmp",
            delete=False
        ) as file:
            temp_path = file.name

            json.dump(expenses_to_save, file, indent=4)

            file.flush()
            os.fsync(file.fileno())

        os.replace(temp_path, file_path)
        temp_path = None

    except PermissionError:
        print("Permission denied! The expenses could not be saved.")
        return False

    except (OSError, TypeError, ValueError):
        print("Error saving expenses! Please try again.")
        return False

    finally:
        if temp_path is not None and os.path.exists(temp_path):
            try:
                os.remove(temp_path)
            except OSError:
                pass

    return True


def load_expenses():
    try:
        with EXPENSES_FILE.open("r", encoding="utf-8") as file:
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

            if not all(key in expense for key in ("category", "description", "amount")):
                invalid_items = True
                continue

            if isinstance(expense["amount"], bool):
                invalid_items = True
                continue

            if not isinstance(expense["amount"], (int, float, str)):
                invalid_items = True
                continue

            try:
                amount = Decimal(str(expense["amount"]))

                if not amount.is_finite() or amount <= 0:
                    invalid_items = True
                    continue

            except (InvalidOperation, ValueError):
                invalid_items = True
                continue

            if (
                not isinstance(expense["category"], str)
                or not expense["category"].strip()
            ):
                invalid_items = True
                continue

            if (
                not isinstance(expense["description"], str)
                or not expense["description"].strip()
            ):
                invalid_items = True
                continue

            clean_category = expense["category"].strip()
            clean_description = expense["description"].strip()

            if clean_category != expense["category"]:
                data_cleaned = True

            if clean_description != expense["description"]:
                data_cleaned = True

            if not isinstance(expense["amount"], str):
                data_cleaned = True

            valid_expense = {
                "category": clean_category,
                "description": clean_description,
                "amount": amount
            }

            valid_expenses.append(valid_expense)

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
