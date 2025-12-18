# ORM Examples in Python

[Home](../README.md#introduction)

This repository contains examples of how to use three popular Object-Relational Mapping (ORM) libraries in Python:

1. SQLAlchemy
2. Django ORM
3. Peewee

Each example demonstrates:

- Defining a model
- Creating a database connection
- Performing basic CRUD operations (Create and Read)

The examples use a simple "User" model with "id", "username", and "email" fields. All examples use SQLite as the database for easy testing and demonstration purposes.

## Repository Structure

- `sqlalchemy_example.py`: [SQLAlchemy ORM example](sqlalchemy_example.py)
- `sqlalchemy_explanation.md`: [Explanation of the SQLAlchemy example](sqlalchemy_explanation.md)
- `django_orm_example.py`: [Django ORM example](django_orm_example/django_orm_example.py)
- `django_orm_example.md`: [Explanation of Django ORM example](django_orm_example/django_orm_example.md)
- `peewee_example.py`: [Peewee ORM example](peewee_example.py)
- `peewee_explanation.md`: [Explanation of the Peewee example](peewee_explanation.md)

## Requirements

- Python 3.6+
- SQLAlchemy (for SQLAlchemy example)
- Django (for Django ORM example)
- Peewee (for Peewee example)

You can install the required libraries using pip:

```
pip install sqlalchemy django peewee
```

Each example can be run independently. Please refer to the individual explanation files for specific instructions on how to run each example.
