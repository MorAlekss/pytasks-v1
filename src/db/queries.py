import sqlite3

DB_PATH = "app.db"

def get_db():
    return sqlite3.connect(DB_PATH)

def get_tasks_by_user(user_id):
    conn = get_db()
    cursor = conn.execute("SELECT * FROM tasks WHERE user_id = ?", (user_id,))
    return cursor.fetchall()

def get_task(task_id):
    conn = get_db()
    cursor = conn.execute("SELECT * FROM tasks WHERE id = ?", (task_id,))
    return cursor.fetchone()

def create_task(user_id, title, description):
    conn = get_db()
    conn.execute("INSERT INTO tasks (user_id, title, description) VALUES (?, ?, ?)", (user_id, title, description))
    conn.commit()
    conn.close()

def update_task(task_id, title, description):
    conn = get_db()
    conn.execute("UPDATE tasks SET title = ?, description = ? WHERE id = ?", (title, description, task_id))
    conn.commit()
    conn.close()

def delete_task(task_id):
    conn = get_db()
    conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    conn.commit()
    conn.close()

def search_tasks(keyword):
    conn = get_db()
    search_term = f"%{keyword}%"
    cursor = conn.execute("SELECT * FROM tasks WHERE title LIKE ?", (search_term,))
    return cursor.fetchall()
