import sqlite3
import os

BASE_DIR = os.path.dirname(__file__)
DB_PATH = os.path.join(BASE_DIR, "data", "urls.db")
SQL_DIR = os.path.join(BASE_DIR, "sql")

os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)


def get_connection():
    return sqlite3.connect(DB_PATH)


def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    with open(os.path.join(SQL_DIR, "init.sql"), "r") as f:
        cursor.executescript(f.read())

    conn.commit()
    conn.close()
