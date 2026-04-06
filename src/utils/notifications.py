import sqlite3

DB_PATH = "app.db"

def get_db():
    return sqlite3.connect(DB_PATH)

def get_unread_notifications(user_id):
    conn = get_db()
    cursor = conn.execute("SELECT * FROM notifications WHERE user_id = ? AND read = 0", (user_id,))
    rows = cursor.fetchall()
    conn.close()
    return rows

def mark_notification_read(notification_id, user_id):
    conn = get_db()
    conn.execute("UPDATE notifications SET read = 1 WHERE id = ? AND user_id = ?", (notification_id, user_id))
    conn.commit()
    conn.close()

def create_notification(user_id, message, type):
    conn = get_db()
    conn.execute("INSERT INTO notifications (user_id, message, type) VALUES (?, ?, ?)", (user_id, message, type))
    conn.commit()
    conn.close()

def delete_old_notifications(user_id, days):
    conn = get_db()
    modifier = f"-{days} days"
    conn.execute("DELETE FROM notifications WHERE user_id = ? AND created_at < datetime('now', ?)", (user_id, modifier))
    conn.commit()
    conn.close()