import os
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Get the directory of the current script
output_dir = os.path.dirname(os.path.abspath(__file__))

# Set the style for Seaborn plots
sns.set_style("whitegrid")

# Generate sample sales data
np.random.seed(42)
start_date = datetime(2023, 1, 1)
dates = [start_date + timedelta(days=i) for i in range(365)]
sales = np.random.normal(1000, 200, 365) + 500 * np.sin(np.arange(365) * 2 * np.pi / 365)
categories = np.random.choice(['Electronics', 'Clothing', 'Books', 'Home & Kitchen'], 365)

# Create DataFrame
df = pd.DataFrame({
    'date': dates,
    'sales': sales,
    'category': categories
})

# Add month column for aggregation
df['month'] = df['date'].dt.to_period('M')

# Convert dates to ordinal for regression plot
df['date_ordinal'] = df['date'].apply(lambda x: x.toordinal())

# Create the plot
plt.figure(figsize=(15, 10))

# Plot 1: Time series of daily sales
plt.subplot(2, 2, 1)
sns.lineplot(x='date', y='sales', data=df)
plt.title('Daily Sales Over Time')
plt.xlabel('Date')
plt.ylabel('Sales ($)')

# Plot 2: Box plot of sales by category
plt.subplot(2, 2, 2)
sns.boxplot(x='category', y='sales', data=df)
plt.title('Sales Distribution by Category')
plt.xlabel('Category')
plt.ylabel('Sales ($)')

# Plot 3: Heatmap of monthly sales
monthly_sales = df.groupby(['month', 'category'])['sales'].sum().unstack()
plt.subplot(2, 2, 3)
sns.heatmap(monthly_sales, cmap='YlOrRd', annot=False)
plt.title('Monthly Sales Heatmap by Category')
plt.xlabel('Category')
plt.ylabel('Month')

# Plot 4: Scatter plot of daily sales with trend line
plt.subplot(2, 2, 4)
sns.regplot(x='date_ordinal', y='sales', data=df, scatter_kws={'alpha':0.5}, line_kws={'color': 'red'})
plt.title('Daily Sales with Trend')
plt.xlabel('Date')
plt.ylabel('Sales ($)')

# Convert ordinal back to dates for x-axis labels
loc = plt.gca().xaxis.get_major_locator()
plt.gca().xaxis.set_major_locator(loc)
plt.gca().xaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: datetime.fromordinal(int(x)).strftime('%Y-%m-%d')))
plt.gcf().autofmt_xdate()

# Adjust layout and save the plot
plt.tight_layout()
output_file_path = os.path.join(output_dir, 'sales_analysis.png')
plt.savefig(output_file_path, dpi=300)

# Display the plot
plt.show()

# Calculate and print some statistics
total_sales = df['sales'].sum()
avg_daily_sales = df['sales'].mean()
best_selling_category = df.groupby('category')['sales'].sum().idxmax()
worst_selling_category = df.groupby('category')['sales'].sum().idxmin()

print(f"Total sales: ${total_sales:.2f}")
print(f"Average daily sales: ${avg_daily_sales:.2f}")
print(f"Best selling category: {best_selling_category}")
print(f"Worst selling category: {worst_selling_category}")