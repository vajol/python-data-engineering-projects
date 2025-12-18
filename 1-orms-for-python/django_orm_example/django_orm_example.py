import os
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "myproject.settings")

import django
django.setup()

def run_example():
    from django.db import connection
    from myproject.models import User
    
    # Ensure the model table is created
    with connection.schema_editor() as schema_editor:
        schema_editor.create_model(User)

    try:
        new_user = User(username='jane_doe', email='jane@example.com')
        new_user.save()

        user = User.objects.get(username='jane_doe')
        print(user)
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    run_example()
    print(f"SQLite database created at: {os.path.abspath('db.sqlite3')}")