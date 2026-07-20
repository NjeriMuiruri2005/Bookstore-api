import os
from dotenv import load_dotenv
from sqlmodel import create_engine, Session

# Load environment variables from the .env file
load_dotenv()

# Retrieve the database URL, falling back to port 5434 for this Bookstore project
DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    DATABASE_URL = "postgresql://postgres:postgres@localhost:5434/bookstore_db"

engine = create_engine(DATABASE_URL, echo=True)

def get_session():
    with Session(engine) as session:
        yield session