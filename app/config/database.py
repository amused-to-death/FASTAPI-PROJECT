import psycopg2
from psycopg2.extras import RealDictCursor
import os
from dotenv import load_dotenv

# Load .env from project root
load_dotenv()

def get_connection():
    """
    Creates and returns a PostgreSQL database connection.
    """
    try:
        conn = psycopg2.connect(
            host=os.getenv("POSTGRES_HOST"),
            port=os.getenv("POSTGRES_PORT"),
            database=os.getenv("POSTGRES_DB"),
            user=os.getenv("POSTGRES_USER"),
            password=os.getenv("POSTGRES_PASSWORD"),
            cursor_factory=RealDictCursor  # optional, allows fetching rows as dictionaries
        )
        return conn
    except Exception as e:
        print("❌ Database Connection Error:", e)
        raise e
