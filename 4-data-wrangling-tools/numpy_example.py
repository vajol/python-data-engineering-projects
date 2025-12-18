import os
# Get the directory of the current script
script_dir = os.path.dirname(os.path.abspath(__file__))

import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime, timedelta

# Generate sample temperature sensor data
np.random.seed(42)  # For reproducibility
num_days = 30
readings_per_day = 24 * 6  # Every 10 minutes

# Generate timestamps
start_date = datetime(2023, 1, 1)
timestamps = np.array([start_date + timedelta(minutes=10*i) for i in range(num_days * readings_per_day)])

# Generate temperature data with some noise and anomalies
base_temp = 20 + 5 * np.sin(np.linspace(0, 2*np.pi*num_days, num_days * readings_per_day))
noise = np.random.normal(0, 0.5, num_days * readings_per_day)
anomalies = np.random.randint(0, num_days * readings_per_day, 5)
temperatures = base_temp + noise

# Add some anomalies
temperatures[anomalies] += np.random.uniform(5, 10, 5)

# Data cleaning: Replace values below absolute zero with NaN
temperatures[temperatures < -273.15] = np.nan

# Basic statistical analysis
mean_temp = np.mean(temperatures)
median_temp = np.median(temperatures)
std_temp = np.std(temperatures)
min_temp = np.min(temperatures)
max_temp = np.max(temperatures)

print(f"Mean temperature: {mean_temp:.2f}°C")
print(f"Median temperature: {median_temp:.2f}°C")
print(f"Standard deviation: {std_temp:.2f}°C")
print(f"Min temperature: {min_temp:.2f}°C")
print(f"Max temperature: {max_temp:.2f}°C")

# Apply rolling average for smoothing (6 readings per hour)
window_size = 6
rolling_avg = np.convolve(temperatures, np.ones(window_size)/window_size, mode='valid')

# Detect anomalies (values more than 3 standard deviations from the mean)
anomaly_threshold = 3 * std_temp
anomalies = np.abs(temperatures - mean_temp) > anomaly_threshold
anomaly_count = np.sum(anomalies)
print(f"Number of anomalies detected: {anomaly_count}")

# Visualize the data
plt.figure(figsize=(12, 6))
plt.plot(timestamps, temperatures, label='Raw Data', alpha=0.5)
plt.plot(timestamps[window_size-1:], rolling_avg, label='1-Hour Rolling Average', linewidth=2)
plt.scatter(timestamps[anomalies], temperatures[anomalies], color='red', label='Anomalies', zorder=5)
plt.xlabel('Date')
plt.ylabel('Temperature (°C)')
plt.title('Temperature Sensor Data Analysis')
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
figure_file_path = os.path.join(script_dir, 'temperature_analysis.png')
plt.savefig(figure_file_path)
plt.close()

print("Analysis complete. Visualization saved as 'temperature_analysis.png'")