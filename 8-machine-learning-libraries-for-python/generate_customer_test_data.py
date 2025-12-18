import os
# Get the directory of the current script
output_dir = os.path.dirname(os.path.abspath(__file__))
import pandas as pd
import numpy as np

# Create a sample dataset
np.random.seed(42)
n_samples = 1000

data = pd.DataFrame({
    'CustomerID': range(1, n_samples + 1),
    'Age': np.random.randint(18, 90, n_samples),
    'Tenure': np.random.randint(0, 10, n_samples),
    'MonthlyCharges': np.random.uniform(20, 200, n_samples),
    'TotalCharges': np.random.uniform(100, 8000, n_samples),
    'InternetService': np.random.choice(['DSL', 'Fiber optic', 'No'], n_samples),
    'Contract': np.random.choice(['Month-to-month', 'One year', 'Two year'], n_samples),
    'Churn': np.random.choice([0, 1], n_samples, p=[0.7, 0.3])  # 30% churn rate
})

# Save the dataset
data_file = os.path.join(output_dir, 'telecom_customer_churn.csv')
data.to_csv(data_file, index=False)