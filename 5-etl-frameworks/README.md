# ETL Frameworks for Python

[Home](../README.md#introduction)

## Introduction

This repository contains examples of how to use three popular Extract, Transform, Load (ETL) frameworks in Python:

1. Apache Spark (via PySpark)
2. DLT (Data Load Tool)
3. dbt (Data Build Tool)

Each example demonstrates:

- Setting up the environment
- Extracting data from a source
- Transforming the data
- Loading the data into a target destination

The examples use a simple dataset of user information for demonstration purposes.

## Repository Structure

- `pyspark_example.py`: [PySpark ETL example](pyspark_example.py)
- `pyspark_explanation.md`: [Explanation of the PySpark example](pyspark_explanation.md)
- `dlt_example.py`: [DLT example](dlt_example.py)
- `dlt_explanation.md`: [Explanation of the DLT example](dlt_explanation.md)
- `dbt_ecommerce_project`: [dbt ecommerce project](dbt_ecommerce_project/README.md)

## Requirements

- Python 3.6+
- Apache Spark and PySpark (for PySpark example)
- DLT (for DLT example)
- dbt (for dbt example)

You can install the required libraries using pip:

```
pip install pyspark dlt dbt-core
```

Each example can be run independently. Please refer to the individual explanation files for specific instructions on how to run each example.

## Note on ETL Frameworks

These frameworks offer different approaches to ETL:

- PySpark is ideal for big data processing and distributed computing.
- DLT focuses on simplifying the loading phase of ETL processes.
- dbt specializes in the transformation of data within data warehouses.

Choose the framework that best fits your specific data processing needs and infrastructure.
