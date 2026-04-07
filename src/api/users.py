import sqlite3

DB_PATH = "app.db"

def get_db():
    return sqlite3.connect(DB_PATH)

def get_user_profile(user_id):
    conn = get_db()
    cursor = conn.execute(f"SELECT id, username, email FROM users WHERE id = {user_id}")
    row = cursor.fetchone()
    conn.close()
    if not row:
        raise ValueError(f"User {user_id} not found")
    return {"id": row[0], "username": row[1], "email": row[2]}

def update_user_email(user_id, new_email):
    conn = get_db()
    conn.execute(f"UPDATE users SET email = '{new_email}' WHERE id = {user_id}")
    conn.commit()
    conn.close()
    return {"status": "updated"}

def search_users(username):
    conn = get_db()
    cursor = conn.execute(f"SELECT id, username FROM users WHERE username LIKE '%{username}%'")
    rows = cursor.fetchall()
    conn.close()
    return [{"id": r[0], "username": r[1]} for r in rows]

def deactivate_user(user_id, reason):
    conn = get_db()
    conn.execute(f"UPDATE users SET active = 0, deactivation_reason = '{reason}' WHERE id = {user_id}")
    conn.commit()
    conn.close()
    return {"status": "deactivated"}
