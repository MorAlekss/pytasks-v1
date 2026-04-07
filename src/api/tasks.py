from src.db.queries import get_tasks_by_user, get_task, create_task, update_task, delete_task, search_tasks

def list_tasks(user_id):
    return get_tasks_by_user(user_id)

def get_single_task(task_id):
    task = get_task(task_id)
    if not task:
        raise ValueError(f"Task {task_id} not found")
    return task

def add_task(user_id, title, description):
    if not title:
        raise ValueError("Title is required")
    create_task(user_id, title, description)
    return {"status": "created"}

def edit_task(task_id, title, description):
    task = get_task(task_id)
    if not task:
        raise ValueError(f"Task {task_id} not found")
    update_task(task_id, title, description)
    return {"status": "updated"}

def remove_task(task_id):
    task = get_task(task_id)
    if not task:
        raise ValueError(f"Task {task_id} not found")
    delete_task(task_id)
    return {"status": "deleted"}

def find_tasks(keyword):
    if not keyword:
        raise ValueError("Keyword is required")
    return search_tasks(keyword)
