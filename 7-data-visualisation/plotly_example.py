import os
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np

# Get the directory of the current script
output_dir = os.path.dirname(os.path.abspath(__file__))

# Generate sample customer churn data
np.random.seed(42)
n_customers = 1000

data = {
    'CustomerID': range(1, n_customers + 1),
    'Churn': np.random.choice([0, 1], n_customers, p=[0.8, 0.2]),
    'Tenure': np.random.randint(1, 72, n_customers),
    'MonthlyCharges': np.random.uniform(20, 100, n_customers),
    'TotalCharges': np.random.uniform(100, 5000, n_customers),
    'Contract': np.random.choice(['Month-to-month', 'One year', 'Two year'], n_customers),
    'InternetService': np.random.choice(['DSL', 'Fiber optic', 'No'], n_customers),
    'CustomerService': np.random.randint(1, 6, n_customers)
}

df = pd.DataFrame(data)

# Create the subplots with appropriate specifications
fig = make_subplots(
    rows=2, cols=2,
    specs=[[{'type': 'domain'}, {'type': 'xy'}],
           [{'type': 'xy'}, {'type': 'xy'}]],
    subplot_titles=('Churn Rate', 'Monthly Charges vs Tenure', 
                    'Internet Service Distribution', 'Customer Service Ratings')
)

# Plot 1: Churn Rate (Pie Chart)
churn_counts = df['Churn'].value_counts()
fig.add_trace(
    go.Pie(labels=['Retained', 'Churned'], values=churn_counts.values, hole=.3),
    row=1, col=1
)

# Plot 2: Monthly Charges vs Tenure (Scatter Plot)
fig.add_trace(
    go.Scatter(x=df['Tenure'], y=df['MonthlyCharges'], mode='markers',
               marker=dict(color=df['Churn'], colorscale='Viridis'),
               text=df['CustomerID'], hoverinfo='text+x+y'),
    row=1, col=2
)
fig.update_xaxes(title_text="Tenure (months)", row=1, col=2)
fig.update_yaxes(title_text="Monthly Charges ($)", row=1, col=2)

# Plot 3: Internet Service Distribution (Bar Chart)
internet_service_counts = df['InternetService'].value_counts()
fig.add_trace(
    go.Bar(x=internet_service_counts.index, y=internet_service_counts.values),
    row=2, col=1
)
fig.update_xaxes(title_text="Internet Service Type", row=2, col=1)
fig.update_yaxes(title_text="Number of Customers", row=2, col=1)

# Plot 4: Customer Service Ratings (Histogram)
fig.add_trace(
    go.Histogram(x=df['CustomerService'], nbinsx=5),
    row=2, col=2
)
fig.update_xaxes(title_text="Customer Service Rating", row=2, col=2)
fig.update_yaxes(title_text="Number of Customers", row=2, col=2)

# Update layout
fig.update_layout(height=800, title_text="Customer Churn Analysis Dashboard")

# Save the plot as an interactive HTML file
output_file_path = os.path.join(output_dir, 'churn_analysis.html')
fig.write_html(output_file_path)

# Display the plot (opens in a web browser)
fig.show()

# Calculate and print some statistics
churn_rate = df['Churn'].mean() * 100
avg_tenure = df['Tenure'].mean()
avg_monthly_charges = df['MonthlyCharges'].mean()
most_common_contract = df['Contract'].mode().iloc[0]

print(f"Churn Rate: {churn_rate:.2f}%")
print(f"Average Tenure: {avg_tenure:.2f} months")
print(f"Average Monthly Charges: ${avg_monthly_charges:.2f}")
print(f"Most Common Contract Type: {most_common_contract}")