import os
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, year, month, dayofmonth, hour, sum, avg, count, when

# Get the current script's directory
current_dir = os.path.dirname(os.path.abspath(__file__))

# Set up paths
data_dir = os.path.join(current_dir, "data")
output_dir = os.path.join(current_dir, "output")

# Initialize Spark session
spark = SparkSession.builder \
    .appName("E-commerce Data Processing") \
    .master("local[*]") \
    .getOrCreate()

# Load sales data
sales_df = spark.read.csv(os.path.join(data_dir, "sales_data.csv"), header=True, inferSchema=True)

# Data cleaning and transformation
cleaned_sales = sales_df.dropna() \
    .filter(col("total_amount") > 0) \
    .withColumn("sale_date", col("sale_timestamp").cast("date")) \
    .withColumn("sale_year", year("sale_timestamp")) \
    .withColumn("sale_month", month("sale_timestamp")) \
    .withColumn("sale_day", dayofmonth("sale_timestamp")) \
    .withColumn("sale_hour", hour("sale_timestamp"))

# Aggregate sales data
daily_sales = cleaned_sales.groupBy("sale_date", "product_category", "sale_year", "sale_month") \
    .agg(
        sum("total_amount").alias("total_sales"),
        avg("total_amount").alias("avg_sale_value"),
        count("order_id").alias("num_orders")
    )

# Identify top selling products
top_products = cleaned_sales.groupBy("product_id", "product_name") \
    .agg(sum("quantity").alias("total_quantity_sold")) \
    .orderBy(col("total_quantity_sold").desc()) \
    .limit(10)

# Join with product data for more insights
product_df = spark.read.parquet(os.path.join(data_dir, "product_data.parquet"))

sales_with_product_info = cleaned_sales.join(
    product_df, 
    on="product_id", 
    how="left"
)

# Calculate profit margins
sales_with_margins = sales_with_product_info.withColumn(
    "profit_margin", 
    (col("total_amount") - col("cost_price") * col("quantity")) / col("total_amount")
)

# Analyze customer behavior
customer_segments = sales_with_margins.groupBy("customer_id") \
    .agg(
        sum("total_amount").alias("total_spent"),
        avg("profit_margin").alias("avg_profit_margin"),
        count("order_id").alias("num_orders")
    ) \
    .withColumn(
        "customer_segment",
        when(col("total_spent") > 1000, "High Value")
        .when(col("total_spent") > 500, "Medium Value")
        .otherwise("Low Value")
    )

# Write results to output directory
daily_sales.write \
    .partitionBy("sale_year", "sale_month") \
    .parquet(os.path.join(output_dir, "daily_sales"), mode="overwrite")

top_products.write \
    .parquet(os.path.join(output_dir, "top_products"), mode="overwrite")

customer_segments.write \
    .parquet(os.path.join(output_dir, "customer_segments"), mode="overwrite")

# Stop Spark session
spark.stop()