# CLI expense tracker (Python)

## Write a program: add an expense, show the list, save it to a JSON file. Only built-in libraries (json, sys, argparse)

import json
import sys
import argparse
from datetime import datetime

FILE_NAME = 'expenses.json'

# Function to load expenses from the JSON file
def load_expenses():
    try:
        with open(FILE_NAME, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Warning: Corrupted or empty file. Resetting data.")
        return []
    

# Function to save expenses to the JSON file
def save_expenses(expenses):
    with open(FILE_NAME, 'w') as f:
        json.dump(expenses, f, indent=4)


# Function to add an expense
def add_expense(amount, category, description):
    expenses = load_expenses()
    expense = {
        'amount': amount,
        'category': category,
        'description': description,
        'date': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    }
    expenses.append(expense)
    save_expenses(expenses)

    print(f'Added expense: {amount} in category {category} with description "{description}"')


# Function to show the list of expenses
def show_expenses():
    expenses = load_expenses()
    if not expenses:
        print('No expenses found.')
        return

    for idx, expense in enumerate(expenses, start=1):
        print(f"{idx}. {expense['date']} - ₦{expense['amount']:,.2f} - {expense['category']} - {expense['description']}")


# Main function to handle command-line arguments -CLI setup
def main():
    parser = argparse.ArgumentParser(description='Expense Tracker CLI')
    subparsers = parser.add_subparsers(dest='command')

    # Subparser for adding an expense
    add_parser = subparsers.add_parser('add', help='Add a new expense')
    add_parser.add_argument('amount', type=float, help='Amount of the expense')
    add_parser.add_argument('category', type=str, help='Category of the expense')
    add_parser.add_argument('description', type=str, help='Description of the expense')

    # Subparser for showing expenses
    show_parser = subparsers.add_parser('show', help='Show all expenses')

    args = parser.parse_args()

    if args.command == 'add':
        add_expense(args.amount, args.category, args.description)
    elif args.command == 'show':
        show_expenses()
    else:
        parser.print_help()

if __name__ == '__main__':
    main()


