from auth import register_user, login_user
from database import create_database


# Test user registration
def test_register(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    create_database()

    assert register_user("student", "Test1234") == True


# Test correct login
def test_login(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    create_database()

    register_user("student", "Test1234")

    assert login_user("student", "Test1234") == True


# Test incorrect password
def test_wrong_password(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    create_database()

    register_user("student", "Test1234")

    assert login_user("student", "wrongpassword") == False


# Test duplicate username
def test_duplicate_user(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    create_database()

    register_user("student", "Test1234")

    assert register_user("student", "Test1234") == False