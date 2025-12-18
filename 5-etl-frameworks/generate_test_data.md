# Generating Synthetic E-commerce Data

This Python script creates synthetic datasets for e-commerce sales and product information. It generates two files:

1. `sales_data.csv`: Contains sales transaction data
2. `product_data.parquet`: Contains product information

## Script Overview

The script uses Python's built-in libraries and pandas to generate and write data.

### Data Directory Setup

- Uses `os.path` to get the current script's directory
- Creates a `data` subdirectory if it doesn't exist

### Data Definitions

- Defines product categories and names for various product types

### Functions

#### `generate_sales_data(num_records=1000)`

- Generates synthetic sales records
- Parameters:
  - `num_records`: Number of sales records to generate (default: 1000)
- Returns a list of sales records

#### `generate_product_data(num_products=100)`

- Generates synthetic product data
- Parameters:
  - `num_products`: Number of products to generate (default: 100)
- Returns a pandas DataFrame with product information

#### `write_csv(data, filename)`

- Writes sales data to a CSV file
- Parameters:
  - `data`: List of sales records
  - `filename`: Path to the output CSV file

### Main Execution

1. Generates 10,000 sales records
2. Writes sales data to `sales_data.csv`
3. Generates 100 product records
4. Writes product data to `product_data.parquet`

## Data Structure

### Sales Data (`sales_data.csv`)

- order_id
- customer_id
- product_id
- product_name
- product_category
- quantity
- unit_price
- total_amount
- sale_timestamp

### Product Data (`product_data.parquet`)

- product_id
- product_name
- product_category
- cost_price

# Usage

Run the script to generate both the CSV and Parquet files in the `data` subdirectory:
`python generate_test_data.py`

This will create or overwrite `sales_data.csv` and `product_data.parquet` in the `data` directory.

## Data Generation Details

- Order IDs: Format "ORD-XXXXXX" (X: digits)
- Customer IDs: Format "CUST-XXXX" (X: digits)
- Product IDs: Format "CAT-NAM-XXX" (CAT: category abbreviation, NAM: product name abbreviation, X: digits)
- Product Categories: Electronics, Clothing, Books, Home & Garden, Toys
- Quantities: Random integer between 1 and 5
- Unit Prices: Random float between 10 and 500
- Total Amount: Quantity \* Unit Price
- Sale Timestamp: Random date/time within the year 2022

## Note

The script uses random data generation to create realistic-looking e-commerce data. Adjust the number of records or products by modifying the function calls in the main execution block.
