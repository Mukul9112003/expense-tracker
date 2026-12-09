from app.db.base import Base
from app.db.engine import engine

# Import models so SQLAlchemy knows about all tables
from app.models import User, Category, Expense


def create_tables():
    Base.metadata.create_all(bind=engine)
    print("Database tables created successfully!")


if __name__ == "__main__":
    create_tables()