# Expense Tracker

A command-line Expense Tracker built with Python. It allows users to record, view, filter, categorize, and delete expenses.

The application stores expense records in a JSON file, allowing users to retrieve their data whenever they reopen the program.

## Features

- Add new expenses
- View all recorded expenses
- Filter expenses by category
- View total spending by category
- Delete existing expenses
- Automatically calculate total expenses
- Store and retrieve expenses using JSON
- Validate expense information before saving
- Handle invalid or corrupted JSON data
- Use `Decimal` for accurate monetary calculations
- Save data using temporary-file replacement to reduce the risk of data loss

## How It Works

When the application starts, it loads previously saved expenses from `expenses.json`.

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

The user selects an option to perform an operation.

### Add Expense

The application requests three pieces of information:

- Category
- Description
- Amount

The application validates the information before adding the expense to the expense list.

### View Expenses

Displays all recorded expenses, including their category, description, and amount.

It also calculates and displays the total amount spent.

### Filter Expenses

Allows users to select a category and view only the expenses belonging to that category.

### View By Category

Groups expenses by category and calculates the total amount spent in each category.

Example:

```text
===== EXPENSE SUMMARY BY CATEGORY =====

Food                    ₦25,000.00
Transport               ₦10,000.00
Bills                   ₦15,000.00

Grand Total:            ₦50,000.00
```

### Delete Expense

Displays recorded expenses with numbers so users can select which expense to remove.

Example:

```text
[1] Food - Lunch - ₦3,000.00
[2] Transport - Uber - ₦5,000.00
[3] Bills - Electricity - ₦10,000.00
```

The user enters the corresponding number to delete an expense.

## Data Storage

Expenses are stored in a file named `expenses.json`.

The application uses JSON to preserve expense records between sessions.

- If the JSON file does not exist, the application starts with an empty expense list.
- When the application starts, previously saved expenses are loaded.
- Invalid expense records are identified and removed during data validation.
- Monetary amounts are converted to and stored as strings in JSON to preserve their decimal representation.

The application also uses temporary-file replacement when saving data. This helps prevent an incomplete write from directly overwriting the existing expense file.

The expense file is located relative to the application, so the program can load and save expenses even when launched from a different working directory.

**Note:** `expenses.json` is generated locally when expenses are saved. It is excluded from Git tracking to keep personal expense records out of the public repository.

## Input Validation and Error Handling

The application validates user input before processing expenses.

Examples include:

- Category cannot be empty.
- Description cannot be empty.
- Amount must be a valid number.
- Amount must be greater than zero.
- Non-finite amounts are rejected.
- Invalid menu choices are rejected.
- Invalid expense selections are rejected.
- Invalid or corrupted JSON data is handled.

## Project Structure

```text
expense_tracker/
│
├── expense.py
├── utils.py
├── .gitignore
├── LICENSE
└── README.md
```

The `expenses.json` file is created locally when the application saves expense records and is not tracked by Git.

### `expense.py`

Contains the main program and menu. It controls the application's flow and calls the appropriate functions based on the user's selection.

### `utils.py`

Contains the functions responsible for the main expense operations:

- Adding expenses
- Viewing expenses
- Filtering expenses
- Viewing expenses by category
- Deleting expenses
- Saving expenses
- Loading expenses

### `expenses.json`

Stores expense records locally so they can be retrieved when the application is reopened.

### `.gitignore`

Specifies files and directories that Git should ignore, including Python cache files, virtual environments, and local expense data.

### `LICENSE`

Contains the project's license information.

### `README.md`

Provides information about the project, its features, structure, and usage instructions.

## Requirements

- Python 3
- No external Python packages are required.

## How to Run

Clone or download the repository and open the project directory in your terminal.

**Windows (PowerShell):**

```powershell
py expense.py
```

**Linux/macOS:**

```bash
python3 expense.py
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

## Concepts Practiced

This project provided practical experience with:

- Functions and modular programming
- Lists and dictionaries
- Loops and conditional statements
- User input and validation
- Exception handling
- JSON serialization and deserialization
- File handling
- Decimal arithmetic for monetary calculations
- Temporary files and atomic file replacement
- Organizing a Python project into multiple modules
- Building command-line applications

## Future Improvements

Possible improvements for future versions include:

- Add dates to expenses
- Edit existing expenses
- Search by description
- Set spending limits
- Add monthly expense summaries
- Export expenses to CSV
- Add a graphical user interface
- Add automated tests

## Author

**Uthman Yishawu**