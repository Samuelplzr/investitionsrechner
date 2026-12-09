import sqlite3
from pathlib import Path 

DB_Path = Path("data/payments.db")

def get_connection():
    DB_Path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_Path)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn 

def init_db():
    with get_connection() as conn:
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS payments(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                description TEXT,   
                type TEXT, 
                amount REAL,
                time DATE
                );
        """)    # type can only be deposit and withdrawl

def get_payment(payment_id: int):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT id, description, type, amount, time 
            FROM payments
            WHERE id = ?                
            """, (payment_id,))

        payment = cursor.fetchone()

        if payment is None:
            return None

        return {
            "id":payment[0],
            "description":payment[1],
            "type":payment[2],
            "amount":payment[3],
            "time":payment[4]
        }