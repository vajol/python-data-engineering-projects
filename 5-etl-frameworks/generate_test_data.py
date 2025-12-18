import os
import csv
import pandas as pd
import random
from datetime import datetime, timedelta

# Get the current script's directory
current_dir = os.path.dirname(os.path.abspath(__file__))

# Set up path for data
data_dir = os.path.join(current_dir, "data")

# Create directories if they don't exist
os.makedirs(data_dir, exist_ok=True)

# Define possible values
product_categories = ['Electronics', 'Clothing', 'Books', 'Home & Garden', 'Toys']
product_names = {
        'Electronics': ['Laptop', 'Smartphone', 'Tablet', 'Headphones', 'Camera'],
        'Clothing': ['T-shirt', 'Jeans', 'Dress', 'Jacket', 'Shoes'],
        'Books': ['Novel', 'Textbook', 'Cookbook', 'Biography', 'Self-help'],
        'Home & Garden': ['Lamp', 'Sofa', 'Dining Table', 'Rug', 'Plant'],
        'Toys': ['Action Figure', 'Board Game', 'Puzzle', 'Doll', 'Remote Control Car']
}

def generate_sales_data(num_records=1000):
    # Generate data
    data = []
    start_date = datetime(2022, 1, 1)
    for i in range(num_records):
        order_id = f"ORD-{i+1:06d}"
        customer_id = f"CUST-{random.randint(1, 1000):04d}"
        product_category = random.choice(product_categories)
        product_name = random.choice(product_names[product_category])
        product_id = f"{product_category[:3].upper()}-{product_name.replace(' ', '')[:3].upper()}-{random.randint(1, 100):03d}"
        quantity = random.randint(1, 5)
        unit_price = round(random.uniform(10, 500), 2)
        total_amount = round(quantity * unit_price, 2)
        sale_timestamp = start_date + timedelta(minutes=random.randint(0, 525600))  # 525600 minutes in a year
        
        data.append([
            order_id, customer_id, product_id, product_name, product_category,
            quantity, unit_price, total_amount, sale_timestamp
        ])

    return data

sales_data = os.path.join(data_dir, 'sales_data.csv')

def generate_product_data(num_products=100):
    data = []
    for _ in range(num_products):
        category = random.choice(product_categories)
        name = random.choice(product_names[category])
        product_id = f"{category[:3].upper()}-{name.replace(' ', '')[:3].upper()}-{random.randint(1, 100):03d}"
        cost_price = round(random.uniform(5, 400), 2)
        data.append({
            'product_id': product_id,
            'product_name': name,
            'product_category': category,
            'cost_price': cost_price
        })
    
    return pd.DataFrame(data)

def write_csv(data, filename=sales_data):
    with open(filename, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['order_id', 'customer_id', 'product_id', 'product_name', 'product_category',
                         'quantity', 'unit_price', 'total_amount', 'sale_timestamp'])
        writer.writerows(data)

if __name__ == "__main__":
    sales_data = generate_sales_data(10000)  # Generate 10,000 records
    
    write_csv(sales_data)
    print("sales_data.csv file has been generated.")

    # Generate product data
    product_data = generate_product_data(100)  # Generate 100 products
    
    # Write to parquet file
    product_data.to_parquet(os.path.join(data_dir, 'product_data.parquet'))
    print("product_data.parquet file has been generated in the data directory.")