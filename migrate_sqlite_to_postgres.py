import os
import sqlite3
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import make_url

load_dotenv()

SQLITE_PATH = Path(__file__).resolve().parent / "contacts.db"
DATABASE_URL = os.environ["DATABASE_URL"]

# Safety: Only allow the personal CareConnect database
url = make_url(DATABASE_URL)

if (
    url.database != "careconnect_db"
    or url.username != "careconnect_user"
    or url.host not in ("localhost", "127.0.0.1")
):
    raise RuntimeError("Unsafe PostgreSQL database target!")

if not SQLITE_PATH.exists():
    raise FileNotFoundError("Original SQLite database not found!")

sqlite_conn = sqlite3.connect(
    f"{SQLITE_PATH.as_uri()}?mode=ro",
    uri=True
)
sqlite_conn.row_factory = sqlite3.Row

engine = create_engine(DATABASE_URL)

try:
    # Read existing records without modifying SQLite
    sqlite_contacts = [
        dict(row)
        for row in sqlite_conn.execute(
            "SELECT * FROM contacts ORDER BY id"
        )
    ]

    print(f"SQLite contacts found: {len(sqlite_contacts)}")

    # A single transaction ensures all-or-nothing migration
    with engine.begin() as pg:
        current_db, current_user = pg.execute(
            text("SELECT current_database(), current_user")
        ).one()

        if (
            current_db != "careconnect_db"
            or current_user != "careconnect_user"
        ):
            raise RuntimeError("Connected to unexpected database!")

        existing_count = pg.execute(
            text("SELECT COUNT(*) FROM contacts")
        ).scalar_one()

        if existing_count != 0:
            raise RuntimeError(
                "PostgreSQL contacts table is not empty. "
                "Migration stopped to prevent duplicates."
            )

        insert_sql = text("""
            INSERT INTO contacts (
                id, name, email, phone, company,
                category, notes, created_at,
                hospital_name, department, location
            )
            VALUES (
                :id, :name, :email, :phone, :company,
                :category, :notes, :created_at,
                :hospital_name, :department, :location
            )
        """)

        for contact in sqlite_contacts:
            data = {
                key: contact.get(key)
                for key in (
                    "id", "name", "email", "phone", "company",
                    "category", "notes", "created_at",
                    "hospital_name", "department", "location"
                )
            }

            pg.execute(insert_sql, data)

        # Update the PostgreSQL ID sequence
        pg.execute(text("""
            SELECT setval(
                pg_get_serial_sequence('contacts', 'id'),
                COALESCE((SELECT MAX(id) FROM contacts), 1),
                EXISTS(SELECT 1 FROM contacts)
            )
        """))

        final_count = pg.execute(
            text("SELECT COUNT(*) FROM contacts")
        ).scalar_one()

        if final_count != len(sqlite_contacts):
            raise RuntimeError("Contact count mismatch! Rolling back.")

        print(f"PostgreSQL contacts migrated: {final_count}")

    print("Migration completed successfully!")

finally:
    sqlite_conn.close()
    engine.dispose()