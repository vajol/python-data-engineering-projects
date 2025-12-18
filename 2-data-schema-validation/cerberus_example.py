# pyright: reportMissingTypeStubs=false
from cerberus import Validator

# Define the schema
schema = {
    'username': {'type': 'string', 'minlength': 3, 'maxlength': 30},
    'email': {'type': 'string', 'regex': r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$'},
    'age': {'type': 'integer', 'min': 18, 'max': 99},
    'interests': {'type': 'list', 'schema': {'type': 'string'}}
}

# Create a validator
v = Validator(schema)

# Example data to validate
user_data = {
    'username': 'johndoe',
    'email': 'john@example.com',
    'age': 30,
    'interests': ['python', 'data science', 'hiking']
}

# Validate the data
if v.validate(user_data):
    print("Data is valid!")
else:
    print("Validation errors:", v.errors)

# Try with invalid data
invalid_user = {
    'username': 'jo',  # too short
    'email': 'not_an_email',  # invalid email format
    'age': 15,  # under 18
    'interests': ['python', 42]  # 42 is not a string
}

if v.validate(invalid_user):
    print("Data is valid!")
else:
    print("Validation errors:", v.errors)