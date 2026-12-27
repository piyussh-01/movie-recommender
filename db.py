import os

import mysql.connector
from dotenv import load_dotenv

load_dotenv()


def query(sql, params=(), write=False):
    """Run one SQL statement. Returns rows as dictionaries for SELECTs."""
    conn = mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", "3306")),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", ""),
        database=os.getenv("DB_NAME", "movie_db"),
    )
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute(sql, params)
        if write:
            conn.commit()
            return None
        return cursor.fetchall()
    finally:
        conn.close()
