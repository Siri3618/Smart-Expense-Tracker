import pandas as pd
import os
from datetime import datetime

# CSV file path
CSV_FILE = 'data/expenses.csv'

# Ensure data directory exists
os.makedirs('data', exist_ok=True)

# Initialize CSV if not exists
if not os.path.exists(CSV_FILE):
    df = pd.DataFrame(columns=['Date', 'Description', 'Amount', 'Category'])
    df.to_csv(CSV_FILE, index=False)

def add_expense(date, description, amount, category=None):
    """
    Add a new expense to the CSV file.
    Validates date format (YYYY-MM-DD) and amount (positive float).
    If category is None, auto-categorize based on description.
    """
    try:
        # Validate date
        datetime.strptime(date, '%Y-%m-%d')
    except ValueError:
        raise ValueError("Invalid date format. Use YYYY-MM-DD.")

    try:
        amount = float(amount)
        if amount <= 0:
            raise ValueError("Amount must be a positive number.")
    except ValueError:
        raise ValueError("Amount must be a valid positive number.")

    if category is None:
        category = categorize_expense(description)

    df = pd.read_csv(CSV_FILE)
    new_expense = pd.DataFrame({
        'Date': [date],
        'Description': [description],
        'Amount': [amount],
        'Category': [category]
    })
    df = pd.concat([df, new_expense], ignore_index=True)
    df.to_csv(CSV_FILE, index=False)
    print("Expense added successfully.")

def edit_expense(index, date=None, description=None, amount=None, category=None):
    """
    Edit an existing expense by index (0-based).
    Only updates provided fields.
    """
    df = pd.read_csv(CSV_FILE)
    if index < 0 or index >= len(df):
        raise ValueError("Invalid index.")

    if date:
        try:
            datetime.strptime(date, '%Y-%m-%d')
            df.at[index, 'Date'] = date
        except ValueError:
            raise ValueError("Invalid date format. Use YYYY-MM-DD.")

    if description:
        df.at[index, 'Description'] = description
        if category is None:
            df.at[index, 'Category'] = categorize_expense(description)

    if amount:
        try:
            amount = float(amount)
            if amount <= 0:
                raise ValueError("Amount must be a positive number.")
            df.at[index, 'Amount'] = amount
        except ValueError:
            raise ValueError("Amount must be a valid positive number.")

    if category:
        df.at[index, 'Category'] = category

    df.to_csv(CSV_FILE, index=False)
    print("Expense edited successfully.")

def delete_expense(index):
    """
    Delete an expense by index (0-based).
    """
    df = pd.read_csv(CSV_FILE)
    if index < 0 or index >= len(df):
        raise ValueError("Invalid index.")

    df = df.drop(index).reset_index(drop=True)
    df.to_csv(CSV_FILE, index=False)
    print("Expense deleted successfully.")

def list_expenses():
    """
    Display all expenses in a neat table.
    """
    df = pd.read_csv(CSV_FILE)
    if df.empty:
        print("No expenses found.")
    else:
        print(df.to_string(index=True))

def categorize_expense(description):
    """
    Auto-categorize expense based on keywords in description.
    Simple keyword matching.
    """
    description_lower = description.lower()
    if any(word in description_lower for word in ['food', 'restaurant', 'grocery', 'meal']):
        return 'Food'
    elif any(word in description_lower for word in ['transport', 'bus', 'taxi', 'fuel', 'uber']):
        return 'Transportation'
    elif any(word in description_lower for word in ['entertainment', 'movie', 'game', 'party']):
        return 'Entertainment'
    elif any(word in description_lower for word in ['shopping', 'clothes', 'electronics']):
        return 'Shopping'
    elif any(word in description_lower for word in ['utility', 'electricity', 'water', 'internet']):
        return 'Utilities'
    else:
        return 'Other'