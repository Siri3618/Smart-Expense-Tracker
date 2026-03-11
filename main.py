from expense import add_expense, edit_expense, delete_expense, list_expenses
from analytics import monthly_summary, category_summary, plot_category_bar, plot_monthly_trends
from prediction import predict_next_month

def main():
    """
    CLI interface for the Smart Expense & Budget Predictor.
    """
    while True:
        print("\nSmart Expense & Budget Predictor")
        print("1. Add Expense")
        print("2. Edit Expense")
        print("3. Delete Expense")
        print("4. List Expenses")
        print("5. Monthly Summary")
        print("6. Category Summary")
        print("7. Plot Category Bar")
        print("8. Plot Monthly Trends")
        print("9. Predict Next Month")
        print("10. Exit")

        choice = input("Choose an option (1-10): ").strip()

        if choice == '1':
            date = input("Enter date (YYYY-MM-DD): ").strip()
            description = input("Enter description: ").strip()
            amount = input("Enter amount: ").strip()
            category = input("Enter category (or leave blank for auto): ").strip()
            category = category if category else None
            try:
                add_expense(date, description, amount, category)
            except ValueError as e:
                print(f"Error: {e}")

        elif choice == '2':
            list_expenses()
            try:
                index = int(input("Enter index to edit: ").strip())
                date = input("Enter new date (YYYY-MM-DD, or leave blank): ").strip()
                date = date if date else None
                description = input("Enter new description (or leave blank): ").strip()
                description = description if description else None
                amount = input("Enter new amount (or leave blank): ").strip()
                amount = amount if amount else None
                category = input("Enter new category (or leave blank): ").strip()
                category = category if category else None
                edit_expense(index, date, description, amount, category)
            except ValueError as e:
                print(f"Error: {e}")

        elif choice == '3':
            list_expenses()
            try:
                index = int(input("Enter index to delete: ").strip())
                delete_expense(index)
            except ValueError as e:
                print(f"Error: {e}")

        elif choice == '4':
            list_expenses()

        elif choice == '5':
            monthly_summary()

        elif choice == '6':
            category_summary()

        elif choice == '7':
            plot_category_bar()

        elif choice == '8':
            plot_monthly_trends()

        elif choice == '9':
            predict_next_month()

        elif choice == '10':
            print("Exiting...")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()