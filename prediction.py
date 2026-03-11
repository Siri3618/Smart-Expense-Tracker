import pandas as pd
from sklearn.linear_model import LinearRegression
from expense import CSV_FILE

def predict_next_month():
    """
    Predict total next month expense using linear regression from past months.
    """
    df = pd.read_csv(CSV_FILE)
    if df.empty or len(df) < 2:
        print("Not enough data for prediction.")
        return

    df['Date'] = pd.to_datetime(df['Date'])
    df['Month'] = df['Date'].dt.to_period('M')
    monthly_total = df.groupby('Month')['Amount'].sum().reset_index()
    monthly_total['Month_Num'] = range(len(monthly_total))

    if len(monthly_total) < 2:
        print("Not enough monthly data for prediction.")
        return

    X = monthly_total[['Month_Num']]
    y = monthly_total['Amount']

    model = LinearRegression()
    model.fit(X, y)

    next_month_num = len(monthly_total)
    prediction = model.predict([[next_month_num]])[0]
    print(f"Predicted expense for next month: ${prediction:.2f}")