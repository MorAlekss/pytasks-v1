import sys
sys.path.insert(0, '.')
from src.utils.validation import is_email_taken, is_username_taken

def test_email_not_taken():
    result = is_email_taken("nonexistent@test.com")
    assert result == False

def test_username_not_taken():
    result = is_username_taken("nonexistentuser123")
    assert result == False

print("tests ok")
