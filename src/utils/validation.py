import sqlite3

DB_PATH = "app.db"

def get_db():
    return sqlite3.connect(DB_PATH)

def is_email_taken(email):
    conn = get_db()
    cursor = conn.execute("SELECT id FROM users WHERE email = ?", (email,))
    result = cursor.fetchone()
    conn.close()
    return result is not None

def is_username_taken(username):
    conn = get_db()
    cursor = conn.execute("SELECT id FROM users WHERE username = ?", (username,))
    result = cursor.fetchone()
    conn.close()
    return result is not None

def get_user_task_count(user_id):
    conn = get_db()
    cursor = conn.execute("SELECT COUNT(*) FROM tasks WHERE user_id = ?", (user_id,))
    count = cursor.fetchone()[0]
    conn.close()
    return count

def validate_task_ownership(task_id, user_id):
    conn = get_db()
    cursor = conn.execute("SELECT id FROM tasks WHERE id = ? AND user_id = ?", (task_id, user_id))
    result = cursor.fetchone()
    conn.close()
    return result is not None
