from pydantic import BaseModel, EmailStr, ValidationError
from typing import Optional

class User(BaseModel):
    name: str
    email: EmailStr
    age: int
    is_active: Optional[bool] = True

def create_user(user_data: dict):
    try:
        user = User(**user_data)
        return f"User created: {user}"
    except ValidationError as e:
        return f"Validation error: {e}"

# Valid user data
valid_user = {
    "name": "Alice Smith",
    "email": "alice@example.com",
    "age": 30
}

# Invalid user data
invalid_user = {
    "name": "Bob Johnson",
    "email": "invalid-email",
    "age": "twenty"
}

print(create_user(valid_user))
print(create_user(invalid_user))