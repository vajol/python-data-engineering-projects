import os
import pandas as pd
import numpy as np

# Get the directory of the current script
output_dir = os.path.dirname(os.path.abspath(__file__))

# Generate synthetic energy consumption data
np.random.seed(42)
date_rng = pd.date_range(start='2020-01-01', end='2023-12-31', freq='D')
n_samples = len(date_rng)

# Base consumption
base_consumption = np.random.normal(1000, 100, n_samples)

# Add yearly seasonality
yearly_seasonality = 200 * np.sin(np.arange(n_samples) * (2 * np.pi / 365))

# Add weekly patterns
weekly_pattern = 50 * (np.arange(n_samples) % 7 < 5).astype(int)  # Higher consumption on weekdays

# Add some random noise
noise = np.random.normal(0, 50, n_samples)

# Combine all components
consumption = base_consumption + yearly_seasonality + weekly_pattern + noise

# Create DataFrame
df = pd.DataFrame(data={
    'Date': date_rng,
    'Consumption': consumption
})

# Save the dataset
data_file = os.path.join(output_dir, 'energy_consumption.csv')
df.to_csv(data_file, index=False)

print(f"Energy consumption dataset saved to {data_file}")