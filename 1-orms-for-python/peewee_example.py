import os
from peewee import Model, SqliteDatabase, CharField

db_file = "peewee_example.db"
if os.path.exists(db_file):
    os.remove(db_file)

db = SqliteDatabase(db_file)

class User(Model):
    username = CharField(unique=True)
    email = CharField(unique=True)

    class Meta:
        database = db

    def __str__(self):
        return f"User: {self.username}, Email: {self.email}"

def run_example():
    db.connect()
    db.create_tables([User])

    try:
        new_user = User.create(username='alice', email='alice@example.com')
        user = User.get(User.username == 'alice')
        print(user)
    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    run_example()
    print(f"SQLite database created at: {os.path.abspath(db_file)}")