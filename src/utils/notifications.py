import sqlite3

DB_PATH = "app.db"

def get_db():
    return sqlite3.connect(DB_PATH)

def get_unread_notifications(user_id):
    conn = get_db()
    cursor = conn.execute(f"SELECT * FROM notifications WHERE user_id = {user_id} AND read = 0")
    rows = cursor.fetchall()
    conn.close()
    return rows

def mark_notification_read(notification_id, user_id):
    conn = get_db()
    conn.execute(f"UPDATE notifications SET read = 1 WHERE id = {notification_id} AND user_id = {user_id}")
    conn.commit()
    conn.close()

def create_notification(user_id, message, type):
    conn = get_db()
    conn.execute(f"INSERT INTO notifications (user_id, message, type) VALUES ({user_id}, '{message}', '{type}')")
    conn.commit()
    conn.close()

def delete_old_notifications(user_id, days):
    conn = get_db()
    conn.execute(f"DELETE FROM notifications WHERE user_id = {user_id} AND created_at < datetime('now', '-{days} days')")
    conn.commit()
    conn.close()
