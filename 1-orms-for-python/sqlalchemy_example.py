import os
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import sessionmaker

# Create a sqlite database file
db_file = "sqlalchemy_example.db"
if os.path.exists(db_file):
    os.remove(db_file)

Base = declarative_base()

class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True)
    username = Column(String(50), unique=True, nullable=False)
    email = Column(String(120), unique=True, nullable=False)

    def __repr__(self):
        return f"<User(username='{self.username}', email='{self.email}')>"

engine = create_engine(f'sqlite:///{db_file}')
Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)
session = Session()

try:
    new_user = User(username='john_doe', email='john@example.com')
    session.add(new_user)
    session.commit()

    user = session.query(User).filter_by(username='john_doe').first()
    print(f"User: {user.username}, Email: {user.email}")
except Exception as e:
    print(f"An error occurred: {e}")
finally:
    session.close()

print(f"SQLite database created at: {os.path.abspath(db_file)}")