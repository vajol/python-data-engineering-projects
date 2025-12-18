# Pydantic Simple Example Explanation

[Home](../2-data-schema-validation/README.md#data-and-schema-validation-examples-in-python)

This document explains a Python code example that uses Pydantic to model and validate data, provided in `pydantic_simple_example.py`.

## Overview

To demonstrate Pydantic's capabilities, we'll create a simple example that:

1. Defines a data model for a user
2. Creates a valid user instance
3. Attempts to create an invalid user instance to show validation

## Code Explanation

### Imports and Base Setup

1. We import the necessary modules from Pydantic and the typing library.
2. We define a User class that inherits from BaseModel. This class defines the structure and types of our user data:

- `name` is a required string
- `email` is a required EmailStr (Pydantic's email validator)
- `age` is a required integer
- `is_active` is an optional boolean with a default value of True

3. We create a create_user function that takes a dictionary of user data, attempts to create a User instance, and returns a success or error message.

4. We define two sets of user data:

- `valid_user` has correct types for all fields
- `invalid_user` has an invalid email format and an incorrect age type

5. We call create_user with both sets of data and print the results.

## Running the Example

When run, this script will:

- Successfully create a User instance for the valid data
- Fail to create a User instance for the invalid data, showing validation errors

This example demonstrates how Pydantic can automatically validate data types and formats, catching errors before they can cause issues in your application. It's particularly useful in data engineering for ensuring data quality and consistency when working with external data sources or APIs.

1. Ensure you have Pydantic installed:

   ```
   pip install pydantic
   ```

2. Install email-validator (optional): If you want to use the EmailStr type.

   ```
   pip install email-validator
   ```

3. Run the script:

   ```
   python pydantic_simple_example.py
   ```
