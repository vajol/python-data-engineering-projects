import dask.dataframe as dd
import pandas as pd
import numpy as np
import os

# Get the absolute path of the script's directory
script_dir = os.path.dirname(os.path.abspath(__file__))

# Define the logs directory
logs_dir = os.path.join(script_dir, 'logs')

# Simulate creating large log files
def create_sample_logs(num_files, rows_per_file):
    for i in range(num_files):
        df = pd.DataFrame({
            'timestamp': pd.date_range(start='2023-01-01', periods=rows_per_file, freq='S'),
            'user_id': np.random.randint(1, 1001, rows_per_file),
            'action': np.random.choice(['click', 'view', 'purchase'], rows_per_file),
            'value': np.random.randint(1, 100, rows_per_file)
        })
        file_path = os.path.join(logs_dir, f'log_file_{i}.csv')
        df.to_csv(file_path, index=False)

# Create sample log files
os.makedirs(logs_dir, exist_ok=True)
create_sample_logs(num_files=10, rows_per_file=1000000)

# Read all CSV files in the logs directory
logs_pattern = os.path.join(logs_dir, '*.csv')
logs = dd.read_csv(logs_pattern)

# Perform operations on the data
user_activity = logs.groupby('user_id').agg({
    'action': 'count',
    'value': 'sum'
}).reset_index()

# Compute the result
result = user_activity.compute()

# Write the result to a new CSV file
output_file = os.path.join(script_dir, 'user_activity_summary.csv')
result.to_csv(output_file, index=False)

print(f"Processing complete. Results saved to {output_file}")