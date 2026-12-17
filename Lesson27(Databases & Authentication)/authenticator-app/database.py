import sqlite3 # library to work with sql databases

def get_db_connection():
    conn = sqlite3.connect("database.db") # opens or creates a databases(if not exists)
    conn.row_factory = sqlite3.Row # allows us to access columns by name
    return conn # closing connection

def create_table():
    conn = get_db_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()

create_table()