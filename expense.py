
import os

from utils import (
    add_expense,
    view_expenses,
    delete_expense,
    view_by_category,
    filter_expense,
    save_expenses,
    load_expenses
)


def display_menu():
    print()
    print("===== EXPENSE TRACKER =====")
    print("[1] Add Expense")
    print("[2] View Expenses")
    print("[3] Filter Expenses")
    print("[4] View By Category")
    print("[5] Delete Expense")
    print("[6] Exit")


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def pause_and_wait():
    input("Press Enter to continue...")
    clear_screen()


def display_title(title):
    print(f"===== {title} =====")


def main():
    expenses = load_expenses()

    print("Welcome to the Expense Tracker!")

    while True:
        display_menu()

        try:
            menu = int(input("Choose an option:  "))
        except ValueError:
            print("Invalid input! Please enter a number from 1 to 6.")
            pause_and_wait()
            continue

        if menu == 1:
            display_title("ADD EXPENSE")
            added = add_expense(expenses)

            if added:
                saved = save_expenses(expenses)

                if not saved:
                    expenses.pop()
                    print("The expense was not saved, so the change was undone.")

            pause_and_wait()

        elif menu == 2:
            display_title("VIEW EXPENSES")
            view_expenses(expenses)
            pause_and_wait()

        elif menu == 3:
            display_title("FILTER EXPENSES")
            filter_expense(expenses)
            pause_and_wait()

        elif menu == 4:
            display_title("EXPENSES BY CATEGORY")
            view_by_category(expenses)
            pause_and_wait()

        elif menu == 5:
            display_title("DELETE EXPENSE")
            deleted = delete_expense(expenses)

            if deleted:
                index, deleted_expense = deleted
                saved = save_expenses(expenses)

                if not saved:
                    expenses.insert(index, deleted_expense)
                    print("The expense was not saved, so the deletion was undone.")

            pause_and_wait()

        elif menu == 6:
            if save_expenses(expenses):
                print("Goodbye! Thanks for using Expense Tracker.")
                break

            print("Your expenses could not be saved. Please try again.")

        else:
            print("Invalid input! Please enter a number from 1 to 6.")
            pause_and_wait()


if __name__ == "__main__":
    main()
