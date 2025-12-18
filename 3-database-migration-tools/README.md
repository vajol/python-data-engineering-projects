# Database Migration Tools in Python

[Home](../README.md#introduction)

This repository contains examples of how to use three popular database migration tools in Python:

1. Alembic
2. Django Migrations
3. Flask-Migrate

Each example demonstrates:

- Setting up the migration environment
- Creating an initial migration
- Applying migrations
- Rolling back migrations

The examples use a simple "User" table with "id", "username", and "email" columns. All examples use SQLite as the database for easy testing and demonstration purposes.

## Repository Structure

- `alembic_example/`: [Alembic migration example](./alembic_example/README.md)
  - `alembic.ini`: Alembic configuration file
  - `migrations/`: Directory for Alembic migration scripts
  - `models.py`: SQLAlchemy model definitions
  - `README.md`: Instructions for running Alembic migrations
- `django_migrations_example/`: [Django migrations example](./django_migrations_example/README.md)
  - `manage.py`: Django management script
  - `myapp/`: Django app directory
    - `models.py`: Django model definitions
    - `migrations/`: Directory for Django migration files
  - `README.md`: Instructions for running Django migrations
- `flask_migrate_example/`: [Flask-Migrate example](./flask_migrate_example/README.md)
  - `app.py`: Flask application with Flask-Migrate setup
  - `models.py`: SQLAlchemy model definitions
  - `migrations/`: Directory for Flask-Migrate migration scripts
  - `README.md`: Instructions for running Flask-Migrate migrations

## Requirements

- Python 3.6+
- Alembic (for Alembic example)
- Django (for Django migrations example)
- Flask and Flask-Migrate (for Flask-Migrate example)

You can install the required libraries using pip:

```
pip install alembic django Flask Flask-Migrate
```

Each example can be run independently. Please refer to the individual README files in each example directory for specific instructions on how to run the migrations.

## Key Differences

- Alembic: Standalone migration tool, often used with SQLAlchemy
- Django Migrations: Integrated into Django's ORM system
- Flask-Migrate: Flask extension that wraps Alembic for use with Flask applications

These tools help manage database schema changes over time, allowing for version control of your database structure and smooth collaboration in team environments.
