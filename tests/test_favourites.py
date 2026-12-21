from database import create_database
from favourites import (
    add_favourite,
    get_favourites,
    update_favourite,
    delete_favourite
)
from auth import register_user


# Test adding a favourite player
def test_add_favourite(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    create_database()
    register_user("student", "Test1234")

    result = add_favourite(
        "student", "LeBron James", "GOAT"
    )

    assert result is True


# Test reading favourite players
def test_get_favourites(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    create_database()
    register_user("student", "Test1234")

    add_favourite("student", "LeBron James", "GOAT")

    assert get_favourites("student") == [
        ("LeBron James", "GOAT")
    ]


# Test updating a favourite player
def test_update_favourite(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    create_database()
    register_user("student", "Test1234")

    add_favourite("student", "LeBron James", "GOAT")

    result = update_favourite(
        "student", "LeBron James", "Best player"
    )

    assert result is True

    assert get_favourites("student") == [
        ("LeBron James", "Best player")
    ]


# Test deleting a favourite player
def test_delete_favourite(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    create_database()
    register_user("student", "Test1234")

    add_favourite("student", "LeBron James", "GOAT")

    result = delete_favourite(
        "student", "LeBron James"
    )

    assert result is True
    assert get_favourites("student") == []


# Test duplicate favourite players
def test_duplicate_favourite(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    create_database()
    register_user("student", "Test1234")

    assert add_favourite(
        "student", "LeBron James", "GOAT"
    ) is True

    assert add_favourite(
        "student", "LeBron James", "GOAT"
    ) is False

    assert len(get_favourites("student")) == 1


# Test that users have separate favourites
def test_user_isolation(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    create_database()

    register_user("student1", "Test1234")
    register_user("student2", "Test5678")

    add_favourite("student1", "LeBron James", "GOAT")
    add_favourite("student2", "Kevin Durant", "Great scorer")

    assert get_favourites("student1") == [
        ("LeBron James", "GOAT")
    ]

    assert get_favourites("student2") == [
        ("Kevin Durant", "Great scorer")
    ]

    assert update_favourite(
        "student2", "LeBron James", "Changed note"
    ) is False

    assert delete_favourite(
        "student2", "LeBron James"
    ) is False

    assert get_favourites("student1") == [
        ("LeBron James", "GOAT")
    ]