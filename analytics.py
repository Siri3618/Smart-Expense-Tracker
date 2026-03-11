import pandas as pd
import matplotlib.pyplot as plt
from expense import CSV_FILE

def monthly_summary():
    """
    Calculate total spent, average spending, and highest category per month.
    """
    df = pd.read_csv(CSV_FILE)
    if df.empty:
        print("No expenses found.")
        return

    df['Date'] = pd.to_datetime(df['Date'])
    df['Month'] = df['Date'].dt.to_period('M')

    monthly = df.groupby('Month').agg(
        total_spent=('Amount', 'sum'),
        average_spending=('Amount', 'mean'),
        highest_category=('Category', lambda x: x.value_counts().idxmax() if not x.empty else 'None')
    )

    print("Monthly Summary:")
    print(monthly)

def category_summary():
    """
    Calculate total spent per category.
    """
    df = pd.read_csv(CSV_FILE)
    if df.empty:
        print("No expenses found.")
        return

    category_totals = df.groupby('Category')['Amount'].sum()
    print("Category Summary:")
    print(category_totals)

def plot_category_bar():
    """
    Create a bar chart of total spent per category.
    """
    df = pd.read_csv(CSV_FILE)
    if df.empty:
        print("No expenses found.")
        return

    category_totals = df.groupby('Category')['Amount'].sum()
    category_totals.plot(kind='bar', figsize=(10, 6))
    plt.title('Total Spent per Category')
    plt.xlabel('Category')
    plt.ylabel('Amount ($)')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

def plot_monthly_trends():
    """
    Create a line chart of monthly expenses over time.
    """
    df = pd.read_csv(CSV_FILE)
    if df.empty:
        print("No expenses found.")
        return

    df['Date'] = pd.to_datetime(df['Date'])
    df['Month'] = df['Date'].dt.to_period('M')
    monthly_totals = df.groupby('Month')['Amount'].sum()

    monthly_totals.plot(kind='line', figsize=(10, 6), marker='o')
    plt.title('Monthly Expenses Over Time')
    plt.xlabel('Month')
    plt.ylabel('Total Amount ($)')
    plt.xticks(rotation=45)
    plt.grid(True)
    plt.tight_layout()
    plt.show()
