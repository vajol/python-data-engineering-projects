import yfinance as yf
import pandas as pd
import sqlite3
from dagster import op, job, schedule, Definitions, Config, Field, String, Int, In, Out
from datetime import datetime, timedelta

@op(
    config_schema={
        "symbol": Field(String, description="Stock symbol to fetch"),
        "days": Field(Int, default_value=30, description="Number of days of historical data")
    },
    out=Out(pd.DataFrame)
)
def fetch_stock_data(context):
    symbol = context.op_config["symbol"]
    days = context.op_config["days"]
    end_date = datetime.now()
    start_date = end_date - timedelta(days=days)
    
    df = yf.download(symbol, start=start_date, end=end_date)
    df = df.reset_index()
    
    context.log.info(f"Fetched {len(df)} days of data for {symbol}")
    return df

@op(ins={'df': In(pd.DataFrame)}, out=Out(pd.DataFrame))
def calculate_moving_averages(context, df):
    df['MA5'] = df['Close'].rolling(window=5).mean()
    df['MA20'] = df['Close'].rolling(window=20).mean()
    context.log.info("Calculated 5-day and 20-day moving averages")
    return df

@op(ins={'df': In(pd.DataFrame)})
def store_in_database(context, df):
    conn = sqlite3.connect('stocks.db')
    df.to_sql('stock_data', conn, if_exists='replace', index=False)
    conn.close()
    context.log.info(f"Stored {len(df)} rows in the database")

@job
def stock_analysis_job():
    df = fetch_stock_data()
    df_with_ma = calculate_moving_averages(df)
    store_in_database(df_with_ma)

@schedule(cron_schedule="0 18 * * 1-5", job=stock_analysis_job)
def stock_analysis_schedule(context):
    return {"ops": {"fetch_stock_data": {"config": {"symbol": "AAPL", "days": 30}}}}

defs = Definitions(
    jobs=[stock_analysis_job],
    schedules=[stock_analysis_schedule]
)