
import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import create_engine, text, URL

# Load environment variables from project root
BASE_DIR = Path(__file__).resolve().parent.parent

ENV_FILE = BASE_DIR / ".env"

load_dotenv(ENV_FILE, override=True)

print("ENV FILE:", ENV_FILE)
print("ENV FILE EXISTS:", ENV_FILE.exists())
print("PASSWORD LOADED:", bool(os.getenv("PG_PASSWORD")))

# Read database credentials
connection_url = URL.create(
    drivername="postgresql+psycopg2",
    username=os.getenv("PG_USER"),
    password=os.getenv("PG_PASSWORD"),
    host=os.getenv("PG_HOST"),
    port=int(os.getenv("PG_PORT", "5432")),
    database=os.getenv("PG_DATABASE")
)

# Create SQLAlchemy engine
engine = create_engine(connection_url)

def test_connection():

    try:
        with engine.connect() as connection:

            result = connection.execute(
                text("SELECT version();")
            )

            print("PostgreSQL Connected Successfully!")

            print("\nDatabase Version:")
            print(result.scalar())

            db_name = connection.execute(
                text("SELECT current_database();")
            ).scalar()

            print("\nConnected Database:", db_name)

    except Exception as error:
        print("Database Connection Failed!")
        print(error)

if __name__ == "__main__":
    test_connection()
