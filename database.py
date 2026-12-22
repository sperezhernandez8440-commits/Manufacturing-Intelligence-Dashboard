import sqlite3
from pathlib import Path


# Database location

DB_PATH = Path(__file__).with_name("manufacturing.db")


# Connect to database

def connect_database():
    return sqlite3.connect(DB_PATH)


# Create production table

def create_table():

    connection = connect_database()

    try:

        connection.execute("""
            CREATE TABLE IF NOT EXISTS production (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                production_date TEXT NOT NULL,
                line_name TEXT NOT NULL,
                target INTEGER NOT NULL,
                produced INTEGER NOT NULL,
                defects INTEGER NOT NULL,
                downtime INTEGER NOT NULL,
                shift_hours REAL NOT NULL
            )
        """)

        connection.execute("""
            CREATE UNIQUE INDEX IF NOT EXISTS unique_production
            ON production (production_date, line_name)
        """)

        connection.commit()

        print("Production table created successfully.")

    finally:

        connection.close()


# Insert manufacturing records

def insert_production(date, line):

    connection = connect_database()

    try:

        cursor = connection.execute("""
            INSERT INTO production (
                production_date,
                line_name,
                target,
                produced,
                defects,
                downtime,
                shift_hours
            )

            VALUES (?, ?, ?, ?, ?, ?, ?)

            ON CONFLICT(production_date, line_name)
            DO NOTHING
        """, (
            date,
            line["name"],
            line["target"],
            line["produced"],
            line["defects"],
            line["downtime"],
            line["shift_hours"]
        ))

        connection.commit()

        if cursor.rowcount == 1:

            print(f"Saved: {line['name']}")

        else:

            print(f"Already exists: {line['name']}")

    finally:

        connection.close()


# Execute database setup

if __name__ == "__main__":
    create_table()