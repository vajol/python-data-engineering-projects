import os
# Get the directory of the current script
script_dir = os.path.dirname(os.path.abspath(__file__))

import pandas as pd
import numpy as np

# Construct full file paths
sales_file_path = os.path.join(script_dir, 'sales_data.csv')
customer_file_path = os.path.join(script_dir, 'customer_data.csv')

# Load sales and customer data from CSV
sales_df = pd.read_csv(sales_file_path)
customer_df = pd.read_csv(customer_file_path)

# Display basic information about the dataset
print(sales_df.info())

# Clean and preprocess data
sales_df['date'] = pd.to_datetime(sales_df['date'])
sales_df['product'] = sales_df['product'].str.lower()

# Handle missing values
sales_df['quantity'] = sales_df['quantity'].fillna(sales_df['quantity'].mean())

# Create a new column
sales_df['total_revenue'] = sales_df['quantity'] * sales_df['price']

# Basic analysis
print(sales_df['total_revenue'].describe())

# Group and aggregate data
monthly_sales = sales_df.groupby(sales_df['date'].dt.to_period('M'))['total_revenue'].sum()
print(monthly_sales)

# Merge sales data with customer data
merged_df = pd.merge(sales_df, customer_df, on='customer_id', how='left')

# Export results to CSV
analysis_file_path = os.path.join(script_dir, 'sales_analysis.csv')
merged_df.to_csv(analysis_file_path, index=False)

