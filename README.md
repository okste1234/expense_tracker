# Expense Tracker CLI

A simple command-line expense tracker written in Python using only built-in libraries. Track your expenses by adding them with categories and descriptions, and view your expense history.

## Features

- **Add Expenses**: Record expenses with amount, category, and description
- **View Expenses**: Display a list of all recorded expenses with timestamps
- **Persistent Storage**: Expenses are saved to a JSON file (`expenses.json`)
- **Built-in Libraries Only**: Uses only Python's standard library (json, sys, argparse, datetime)
- **Command-Line Interface**: Easy-to-use CLI with subcommands

## Installation

1. Ensure you have Python 3 installed on your system
2. Download or clone the `expense_tracker.py` script to your desired directory

## Usage

Run the script from the command line using Python:

```bash
python3 expense_tracker.py <command> [arguments]
```

### Commands

#### Add an Expense
```bash
python3 expense_tracker.py add <amount> <category> <description>
```

- `amount`: The expense amount (float)
- `category`: Category of the expense (string)
- `description`: Description of the expense (string)

Example:
```bash
python3 expense_tracker.py add 50.00 Food "Lunch at restaurant"
```

#### Show All Expenses
```bash
python3 expense_tracker.py show
```

This displays all expenses in the format:
```
1. 2023-10-15 14:30:00 - ₦50.00 - Food - Lunch at restaurant
```

## File Structure

- `expense_tracker.py`: The main Python script
- `expenses.json`: JSON file where expenses are stored (created automatically)

## Data Format

Expenses are stored as JSON objects with the following structure:

```json
[
  {
    "amount": 50.0,
    "category": "Food",
    "description": "Lunch at restaurant",
    "date": "2023-10-15 14:30:00"
  }
]
```

## Notes

- The script uses Nigerian Naira (₦) as the currency symbol in the display
- Dates are stored in ISO format with timestamps
- If the JSON file is corrupted or missing, the script will start with an empty expense list
- All data is stored locally in the same directory as the script

## License

This project is open source and available under the MIT License.