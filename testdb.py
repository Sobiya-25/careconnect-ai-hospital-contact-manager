import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

load_dotenv()

database_url = os.getenv("DATABASE_URL")

if not database_url:
    raise RuntimeError("DATABASE_URL is missing from .env")

engine = create_engine(database_url, pool_pre_ping=True)

try:
    with engine.connect() as connection:
        result = connection.execute(
            text("SELECT current_database(), current_user")
        )
        database_name, username = result.one()

        if database_name != "careconnect_db" or username != "careconnect_user":
            raise RuntimeError("Connected to an unexpected database or user")

        print("PostgreSQL connection successful!")
        print("Database:", database_name)
        print("User:", username)

except Exception as error:
    print("Connection failed:", error)
finally:
    engine.dispose()