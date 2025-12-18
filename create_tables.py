# create_tables.py
from database import engine
from database_models import Base

def create_all():
    Base.metadata.create_all(bind=engine)
    print("All tables created.")

if __name__ == "__main__":
    create_all()

