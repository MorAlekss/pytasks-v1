import sys
sys.path.insert(0, '.')
from src.db.queries import search_tasks, get_task

def test_search_tasks_returns_list():
    result = search_tasks("test")
    assert isinstance(result, list)

def test_get_task_returns_none_for_missing():
    result = get_task(99999)
    assert result is None

print("tests ok")
