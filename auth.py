import sqlite3
import bcrypt
from database import create_database

# Create a new user
def register_user(username, password):

    if username.strip() == "" or password == "":
        return False

    if len(password.encode("utf-8")) > 72:
        return False

    create_database()

    hashed_password = bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt()
    )

    connection = sqlite3.connect("users.db")
    cursor = connection.cursor()

    try:
        cursor.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            (username, hashed_password.decode("utf-8"))
        )

        connection.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        connection.close()


# Check user login
def login_user(username, password):

    if len(password.encode("utf-8")) > 72:
        return False

    create_database()

    connection = sqlite3.connect("users.db")
    cursor = connection.cursor()

    cursor.execute(
        "SELECT password FROM users WHERE username = ?",
        (username,)
    )

    user = cursor.fetchone()
    connection.close()

    if user is not None:
        return bcrypt.checkpw(
            password.encode("utf-8"),
            user[0].encode("utf-8")
        )

    return False