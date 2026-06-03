import sqlite3
from pathlib import Path


class Database:
    def __init__(self):
        self.db_path = Path(__file__).parent / "expense_tracker.db"

    def get_connection(self):
        """Create and return a database connection."""
        return sqlite3.connect(self.db_path)

    def initialize_database(self):
        """Create required tables if they don't exist."""
        conn = self.get_connection()
        cursor = conn.cursor()

        # Categories Table
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS categories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            category_name TEXT UNIQUE NOT NULL
        )
        """)

        # Transactions Table
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            type TEXT NOT NULL,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            description TEXT,
            transaction_date TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """)

        default_categories = [
            ("Food",),
            ("Travel",),
            ("Shopping",),
            ("Bills",),
            ("Health",),
            ("Salary",),
            ("Freelance",),
            ("Investment",),
            ("Other",)
        ]

        cursor.executemany(
            """
            INSERT OR IGNORE INTO categories(category_name)
            VALUES (?)
            """,
            default_categories
        )

        conn.commit()
        conn.close()


database = Database()