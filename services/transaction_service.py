import pandas as pd
from pathlib import Path

from database.db import database
from models.transaction_model import Transaction


class TransactionService:
    @staticmethod
    def get_total_income():
     conn = database.get_connection()
     cursor = conn.cursor()

     cursor.execute("""
        SELECT COALESCE(SUM(amount), 0)
        FROM transactions
        WHERE type='Income'
    """)

     total = cursor.fetchone()[0]

     conn.close()

     return total


    @staticmethod
    def get_total_expense():
     conn = database.get_connection()
     cursor = conn.cursor()

     cursor.execute("""
        SELECT COALESCE(SUM(amount), 0)
        FROM transactions
        WHERE type='Expense'
    """)

     total = cursor.fetchone()[0]

     conn.close()

     return total


    @staticmethod
    def get_recent_transactions(limit=5):
     conn = database.get_connection()
     cursor = conn.cursor()

     cursor.execute("""
        SELECT *
        FROM transactions
        ORDER BY id DESC
        LIMIT ?
    """, (limit,))

     data = cursor.fetchall()

     conn.close()

     return data

    @staticmethod
    def add_transaction(transaction: Transaction):
        conn = database.get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO transactions
            (type, amount, category, description, transaction_date)
            VALUES (?, ?, ?, ?, ?)
        """, (
            transaction.transaction_type,
            transaction.amount,
            transaction.category,
            transaction.description,
            transaction.transaction_date
        ))

        conn.commit()
        conn.close()

    @staticmethod
    def get_all_transactions():
        conn = database.get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT *
            FROM transactions
            ORDER BY transaction_date DESC
        """)

        data = cursor.fetchall()

        conn.close()

        return data

    @staticmethod
    def delete_transaction(transaction_id):
        conn = database.get_connection()
        cursor = conn.cursor()

        cursor.execute(
            "DELETE FROM transactions WHERE id = ?",
            (transaction_id,)
        )

        conn.commit()
        conn.close()

    @staticmethod
    def update_transaction(
            transaction_id,
            transaction_type,
            amount,
            category,
            description,
            transaction_date
    ):
        conn = database.get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            UPDATE transactions
            SET
                type=?,
                amount=?,
                category=?,
                description=?,
                transaction_date=?
            WHERE id=?
        """, (
            transaction_type,
            amount,
            category,
            description,
            transaction_date,
            transaction_id
        ))

        conn.commit()
        conn.close()

    @staticmethod
    def search_transactions(keyword):
        conn = database.get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT *
            FROM transactions
            WHERE
                category LIKE ?
                OR description LIKE ?
        """, (
            f"%{keyword}%",
            f"%{keyword}%"
        ))

        data = cursor.fetchall()

        conn.close()

        return data
    
    @staticmethod
    def get_expense_by_category():

     conn = database.get_connection()
     cursor = conn.cursor()

     cursor.execute("""
        SELECT category, SUM(amount)
        FROM transactions
        WHERE type='Expense'
        GROUP BY category
    """)

     data = cursor.fetchall()

     conn.close()

     return data


    @staticmethod
    def get_income_vs_expense():

     conn = database.get_connection()
     cursor = conn.cursor()

     cursor.execute("""
        SELECT type, SUM(amount)
        FROM transactions
        GROUP BY type
    """)

     data = cursor.fetchall()

     conn.close()

     return data
 
 
    @staticmethod
    def export_to_csv():

     conn = database.get_connection()

     query = """
        SELECT *
        FROM transactions
        ORDER BY transaction_date DESC
    """

     df = pd.read_sql_query(
        query,
        conn
    )

     conn.close()

     reports_folder = Path("reports")
     reports_folder.mkdir(exist_ok=True)

     file_path = reports_folder / "expense_report.csv"

     df.to_csv(
        file_path,
        index=False
    )

     return str(file_path)
 
    @staticmethod
    def export_to_csv():

     conn = database.get_connection()

     query = """
        SELECT *
        FROM transactions
        ORDER BY transaction_date DESC
    """
 
     df = pd.read_sql_query(
        query,
        conn
    )

     conn.close()

     reports_folder = Path("reports")
     reports_folder.mkdir(exist_ok=True)

     file_path = reports_folder / "expense_report.csv"

     df.to_csv(
        file_path,
        index=False
    )

     return str(file_path)
    