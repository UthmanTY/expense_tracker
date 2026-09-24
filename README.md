# Expense Tracker

A simple command-line Expense Tracker built with Python. It allows users to add, view, filter, categorize, and delete expenses. Expenses are saved in a JSON file so they can be loaded again when the program is reopened.

## Features

* Add a new expense
* View all expenses
* Filter expenses by category
* View total spending by category
* Delete an expense
* Automatically calculate total expenses
* Save expenses to a JSON file
* Load saved expenses when the program starts
* Handle invalid or corrupted JSON data
* Validate expense information before saving it

## How It Works

When the program starts, it loads previously saved expenses from `expenses.json`.

The user is then presented with a menu:

```text
===== EXPENSE TRACKER =====

[1] Add Expense
[2] View Expenses
[3] Filter Expenses
[4] View By Category
[5] Delete Expense
[6] Exit
```

The user can select an option to perform an operation.

### Add Expense

The program asks the user for:

* Category
* Description
* Amount

The expense is then added to the expense list.

### View Expenses

Displays all saved expenses along with their category, description, and amount.

It also displays the total amount spent.

### Filter Expenses

Allows the user to search for expenses belonging to a specific category.

The category search is case-insensitive, so entering `food`, `Food`, or `FOOD` will match the same category.

### View By Category

Groups expenses by category and calculates the total amount spent in each category.

For example:

```text
Expense Summary By Category

Food: ₦25,000.00
Transport: ₦10,000.00
Bills: ₦15,000.00

Grand Total: ₦50,000.00
```

### Delete Expense

Displays the expenses with numbers so the user can select which expense to remove.

For example:

```text
[1] Food - Lunch - ₦3,000.00
[2] Transport - Uber - ₦5,000.00
[3] Bills - Electricity - ₦10,000.00
```

The user can enter the corresponding number to delete an expense.

## Data Storage

Expenses are stored in a file called:

```text
expenses.json
```

The project uses JSON to save the expense data so that information is not lost when the program closes.

If the JSON file does not exist, the program starts with an empty expense list.

The program also handles invalid JSON data and invalid expense records without crashing.

## Validation

The project validates user input before adding expenses.

Examples of validation include:

* Category cannot be empty
* Description cannot be empty
* Amount must be a valid number
* Amount must be greater than `0`
* Invalid menu choices are rejected
* Invalid expense numbers are rejected
* Invalid categories are handled
* Invalid data found in the JSON file is removed

## Project Structure

```text
expense-tracker/
│
├── expense.py
├── utils.py
├── expenses.json
└── README.md
```

### `expense.py`

Contains the main program and menu. It controls the flow of the application and calls the appropriate functions based on the user's choice.

### `utils.py`

Contains the functions that handle the main expense operations, including:

* Adding expenses
* Viewing expenses
* Filtering expenses
* Viewing expenses by category
* Deleting expenses
* Saving expenses
* Loading expenses

### `expenses.json`

Stores the expenses so they can be loaded the next time the program runs.

### `README.md`

Contains information about the project, its features, structure, and how to use it.

## Requirements

* Python 3
* No external Python packages are required.

## How to Run

Clone or download the project and open the project folder in your terminal.

Run:

```bash
python expense.py
```

The Expense Tracker menu will appear.

## Example

```text
===== EXPENSE TRACKER =====

[1] Add Expense
[2] View Expenses
[3] Filter Expenses
[4] View By Category
[5] Delete Expense
[6] Exit

> 1

Enter category: Food
Enter description: Lunch
Enter amount: 3000

Expense successfully added!
```

## What I Learned

This project helped me practice:

* Functions
* Lists and dictionaries
* Loops
* Conditional statements
* User input
* Input validation
* Exception handling
* Working with JSON files
* Reading and writing files
* Organizing a Python project into multiple files
* Building a command-line application

## Future Improvements

Possible improvements for future versions include:

* Add dates to expenses
* Edit existing expenses
* Search by description
* Set spending limits
* Add monthly expense summaries
* Export expenses to CSV
* Add a graphical user interface
* Add automated tests

## Author

**Uthman Yishawu**
