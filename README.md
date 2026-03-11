# Smart Expense & Budget Predictor

This is a complete Python project for managing personal expenses with analytics and prediction features.

## Features

- **CRUD Operations**: Add, edit, delete, and list expenses stored in a CSV file.
- **Analytics**: Monthly and category summaries, data visualization with bar and line charts.
- **Prediction**: Simple linear regression to predict next month's expenses.
- **Auto-Categorization**: Automatically assign categories based on keywords in descriptions.
- **CLI Interface**: User-friendly command-line interface for all operations.

## Requirements

- Python 3.x
- pandas
- matplotlib
- scikit-learn

Install dependencies with:
```
pip install -r requirements.txt
```

## Usage

Run the main script:
```
python main.py
```

Follow the menu options to manage your expenses.

## File Structure

- `main.py`: CLI interface and main entry point.
- `expense.py`: Core expense management functions (CRUD, categorization).
- `analytics.py`: Analytics and visualization functions.
- `prediction.py`: Prediction using linear regression.
- `requirements.txt`: Python dependencies.
- `data/expenses.csv`: CSV file to store expense data.