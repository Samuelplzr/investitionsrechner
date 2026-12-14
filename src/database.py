import sqlite3
from datetime import date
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
                type TEXT,
                amount REAL,
                time DATE,
                description TEXT
            );
        """)


def get_all_payments():
    with get_connection() as conn:
        cursor = conn.cursor()
        payments = cursor.execute("""
            SELECT id, type, amount, time, description
            FROM payments""")
        rv = []
        for (id, type, amount, time, description) in payments:
            rv.append({
                "id" : id,
                "type" : type,
                "amount" : amount,
                "time" : date.fromisoformat(time),
                "description" : description
            })
        return rv

def get_all_deposits():
    with get_connection() as conn:
        cursor = conn.cursor()
        payments = cursor.execute("""
            SELECT id, type, amount, time, description
            FROM payments
            WHERE type = 'deposit'""")
        rv = []
        for (id, type, amount, time, description) in payments:
            rv.append({
                "id" : id,
                "type" : type,
                "amount" : amount,
                "time" : date.fromisoformat(time),
                "description" : description
            })
        return rv

def get_all_withdrawals():
    with get_connection() as conn:
        cursor = conn.cursor()
        payments = cursor.execute("""
            SELECT id, type, amount, time, description
            FROM payments
            WHERE type = 'withdrawal'""")
        rv = []
        for (id, type, amount, time, description) in payments:
            rv.append({
                "id" : id,
                "type" : type,
                "amount" : amount,
                "time" : date.fromisoformat(time),
                "description" : description
            })
        return rv

def get_payment(payment_id: int):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT id, type, amount, time, description
            FROM payments
            WHERE id = ?
        """, (payment_id,))

        payment = cursor.fetchone()

        if payment is None:
            return None
        else:
            return {
                "id": payment[0],
                "type": payment[1],
                "amount": payment[2],
                "time": date.fromisoformat(payment[3]),
                "description": payment[4]
            }


def add_payment(type: str, amount: float, time: date, description: str) -> int:
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO payments (type, amount, time, description)
            VALUES (?, ?, ?, ?)
        """, (type, amount, time.isoformat(), description))
        return cursor.lastrowid


def delete_payment(payment_id: int) -> bool:
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            DELETE FROM payments
            WHERE id = ?
        """, (payment_id,))
        return cursor.rowcount > 0