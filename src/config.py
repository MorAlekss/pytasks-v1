import sqlite3

DB_PATH = "app.db"

def get_db():
    return sqlite3.connect(DB_PATH)

def get_config(key):
    conn = get_db()
    cursor = conn.execute("SELECT value FROM config WHERE key = ?", (key,))
    result = cursor.fetchone()
    conn.close()
    return result[0] if result else None

def set_config(key, value):
    conn = get_db()
    conn.execute("INSERT OR REPLACE INTO config (key, value) VALUES (?, ?)", (key, value))
    conn.commit()
    conn.close()

def delete_config(key):
    conn = get_db()
    conn.execute("DELETE FROM config WHERE key = ?", (key,))
    conn.commit()
    conn.close()
