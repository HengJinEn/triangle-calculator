"""
history.py

SQLite database manager for Triangle Calculator.
"""

import sqlite3
import json
from datetime import datetime


class HistoryManager:

    def __init__(self, db_name="triangle_history.db"):
        self.db_name = db_name
        self.create_table()

    # --------------------------------------------------------
    # Database Connection
    # --------------------------------------------------------

    def connect(self):
        return sqlite3.connect(self.db_name)

    # --------------------------------------------------------
    # Create Table
    # --------------------------------------------------------

    def create_table(self):

        conn = self.connect()
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS history (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                input TEXT NOT NULL,

                triangle TEXT NOT NULL,

                top_sum INTEGER,

                left_sum INTEGER,

                right_sum INTEGER,

                final_digit INTEGER,

                created_at TEXT

            )
        """)

        conn.commit()
        conn.close()

    # --------------------------------------------------------
    # Save Calculation
    # --------------------------------------------------------

    def save(self, result):

        conn = self.connect()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO history
            (
                input,
                triangle,
                top_sum,
                left_sum,
                right_sum,
                final_digit,
                created_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (

            result["input"],

            json.dumps(result["triangle"]),

            result["top"],

            result["left"],

            result["right"],

            result["final"],

            datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        ))

        conn.commit()
        conn.close()

    # --------------------------------------------------------
    # Get All History
    # --------------------------------------------------------

    def get_all(self):

        conn = self.connect()

        conn.row_factory = sqlite3.Row

        cursor = conn.cursor()

        cursor.execute("""
            SELECT *
            FROM history
            ORDER BY id DESC
        """)

        rows = cursor.fetchall()

        conn.close()

        history = []

        for row in rows:

            history.append({

                "id": row["id"],
                "input": row["input"],
                "triangle": json.loads(row["triangle"]),
                "top": row["top_sum"],
                "left": row["left_sum"],
                "right": row["right_sum"],
                "final": row["final_digit"],
                "created_at": row["created_at"]

            })

        return history

    # --------------------------------------------------------
    # Get One Record
    # --------------------------------------------------------

    def get(self, history_id):

        conn = self.connect()

        conn.row_factory = sqlite3.Row

        cursor = conn.cursor()

        cursor.execute("""
            SELECT *
            FROM history
            WHERE id = ?
        """, (history_id,))

        row = cursor.fetchone()

        conn.close()

        if row is None:
            return None

        return {

            "id": row["id"],
            "input": row["input"],
            "triangle": json.loads(row["triangle"]),
            "top": row["top_sum"],
            "left": row["left_sum"],
            "right": row["right_sum"],
            "final": row["final_digit"],
            "created_at": row["created_at"]

        }

    # --------------------------------------------------------
    # Delete One
    # --------------------------------------------------------

    def delete(self, history_id):

        conn = self.connect()

        cursor = conn.cursor()

        cursor.execute("""
            DELETE FROM history
            WHERE id = ?
        """, (history_id,))

        conn.commit()
        conn.close()

    # --------------------------------------------------------
    # Clear Database
    # --------------------------------------------------------

    def clear(self):

        conn = self.connect()

        cursor = conn.cursor()

        cursor.execute("""
            DELETE FROM history
        """)

        conn.commit()
        conn.close()

    # --------------------------------------------------------
    # Count
    # --------------------------------------------------------

    def count(self):

        conn = self.connect()

        cursor = conn.cursor()

        cursor.execute("""
            SELECT COUNT(*)
            FROM history
        """)

        total = cursor.fetchone()[0]

        conn.close()

        return total