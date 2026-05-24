import sqlite3
from config import DATABASE_NAME

def get_db_connection():
    conn = sqlite3.connect(DATABASE_NAME)   # Connects app → SQLite database.
    conn.row_factory = sqlite3.Row          # row_factory makes rows json friendly.
    return conn