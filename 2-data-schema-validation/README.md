# Data and Schema Validation Tools in Python

[Home](../README.md#introduction)

# Introduction

This repository contains examples of how to use three popular data validation tools in Python:

1. Pydantic
2. Marshmallow
3. Cerberus

Each example demonstrates:

- Defining a schema or data model
- Validating data structures
- Handling validation errors

The examples use a simple "User" data structure with "username", "email", and "age" fields to showcase different validation approaches.

## Repository Structure

- `pydantic_simple_example.py`: [Pydantic simple data validation example](pydantic_simple_example.py)
- `pydantic_simple_example_explanation.md`: [Explanation of the simple Pydantic example](pydantic_simple_example_explanation.md)
- `pydantic_transaction_example.py`: [Pydantic transaction validation example](pydantic_transaction_example.py)
- `pydantic_transaction_example_explanation.md`: [Explanation of transaction Pydantic example](pydantic_transaction_example_explanation.md)
- `marshmallow_example.py`: [Marshmallow schema validation example](marshmallow_example.py)
- `marshmallow_example_explanation.md`: [Explanation of Marshmallow example](marshmallow_example_explanation.md)
- `cerberus_example.py`: [Cerberus schema validation example](cerberus_example.py)
- `cerberus_explanation.md`: [Explanation of the Cerberus example](cerberus_explanation.md)

## Requirements

- Python 3.7+ (for Pydantic v2)
- Pydantic
- Marshmallow
- Cerberus

You can install the required libraries using pip:

```
pip install pydantic marshmallow cerberus
```

Each example can be run independently. Please refer to the individual explanation files for specific instructions on how to run each example.

## Key Differences

- Pydantic: Uses Python type annotations for data validation, serialization, and settings management. It's fast, easy to use, and integrates well with modern Python features.
- Marshmallow: Offers powerful serialization/deserialization and validation through explicit schema definitions. It's particularly useful for complex data transformations.
- Cerberus: Provides a lightweight and extensible data validation library with a focus on flexibility and custom validation rules.

These tools serve different purposes in the data validation ecosystem:

- Pydantic is often used in FastAPI for request/response validation and in configuration management.
- Marshmallow is commonly used for complex object serialization/deserialization, especially in API development.
- Cerberus is favored for its flexibility and ease of defining custom validation rules, making it suitable for various data validation scenarios.

Each tool has its strengths, and the choice between them often depends on the specific requirements of your project.
