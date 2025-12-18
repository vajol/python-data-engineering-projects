import yfinance as yf
import pandas as pd
from dagster import op, job, Definitions

@op
def fetch_stock_data():
    df = yf.download("AAPL", start="2023-01-01", end="2023-12-31")
    return df

@op
def calculate_moving_average(df):
    df['MA20'] = df['Close'].rolling(window=20).mean()
    return df

@op
def print_data(df):
    print(df.tail())

@job
def stock_analysis_job():
    df = fetch_stock_data()
    df_with_ma = calculate_moving_average(df)
    print_data(df_with_ma)

defs = Definitions(
    jobs=[stock_analysis_job]
)