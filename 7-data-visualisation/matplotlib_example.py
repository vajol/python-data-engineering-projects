import os
# Get the directory of the current script
output_dir = os.path.dirname(os.path.abspath(__file__))
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from datetime import datetime, timedelta

# Simulate weather data
np.random.seed(42)
start_date = datetime(2023, 1, 1)
dates = [start_date + timedelta(days=i) for i in range(365)]
temperatures = np.random.normal(15, 10, 365) + 5 * np.sin(np.arange(365) * 2 * np.pi / 365)

# Create DataFrame
df = pd.DataFrame({'date': dates, 'temperature': temperatures})

# Calculate moving average
df['moving_avg'] = df['temperature'].rolling(window=7).mean()

# Create the plot
plt.figure(figsize=(12, 6))

# Plot daily temperatures
plt.plot(df['date'], df['temperature'], label='Daily Temperature', alpha=0.5)

# Plot moving average
plt.plot(df['date'], df['moving_avg'], label='7-day Moving Average', color='red')

# Highlight seasons
seasons = [
    ('Winter', datetime(2023, 1, 1), datetime(2023, 3, 20)),
    ('Spring', datetime(2023, 3, 21), datetime(2023, 6, 20)),
    ('Summer', datetime(2023, 6, 21), datetime(2023, 9, 22)),
    ('Fall', datetime(2023, 9, 23), datetime(2023, 12, 20)),
    ('Winter', datetime(2023, 12, 21), datetime(2023, 12, 31))
]

for season, start, end in seasons:
    plt.axvspan(start, end, alpha=0.2, label=season if season not in plt.gca().get_legend_handles_labels()[1] else "")

# Customize the plot
plt.title('Daily Temperatures and 7-day Moving Average (2023)')
plt.xlabel('Date')
plt.ylabel('Temperature (°C)')
plt.legend()
plt.grid(True, linestyle='--', alpha=0.7)

# Rotate and align the tick labels so they look better
plt.gcf().autofmt_xdate()

# Save the plot
plt.tight_layout()
# Construct full file paths
output_file_path = os.path.join(output_dir, 'temperature_analysis.png')
plt.savefig(output_file_path, dpi=300)

# Display the plot
plt.show()

# Calculate and print some statistics
hottest_day = df.loc[df['temperature'].idxmax()]
coldest_day = df.loc[df['temperature'].idxmin()]

print(f"Hottest day: {hottest_day['date'].strftime('%Y-%m-%d')} with {hottest_day['temperature']:.2f}°C")
print(f"Coldest day: {coldest_day['date'].strftime('%Y-%m-%d')} with {coldest_day['temperature']:.2f}°C")
print(f"Average temperature: {df['temperature'].mean():.2f}°C")