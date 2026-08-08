import sqlite3
import os

# This finds the exact folder your database.py file is in
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# This glues that folder path to "pingbot.db"
DB_PATH = os.path.join(BASE_DIR, "pingbot.db")

# We will use this function in main.py to connect safely
def get_db_connection():
    return sqlite3.connect(DB_PATH)

def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # The sites table (you already have this)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS sites (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            url TEXT NOT NULL UNIQUE
        )
    ''')
    
    # THE NEW PINGS TABLE:
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS pings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            site_id INTEGER,
            status TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(site_id) REFERENCES sites(id)
        )
    ''')
    
    conn.commit()
    conn.close()
    print(f"Database locked and loaded at: {DB_PATH}")

if __name__ == "__main__":
    init_db()