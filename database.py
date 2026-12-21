
import sqlite3

# Create the database
def create_database():
    connection = sqlite3.connect("users.db")
    cursor = connection.cursor()

    # Create users table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    """)

    # Create favourites table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS favourites (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            player_name TEXT NOT NULL,
            note TEXT,
            UNIQUE(username, player_name)
        )
    """)

    # Save changes
    connection.commit()

    # Close the database connection
    connection.close()


if __name__ == "__main__":
    create_database()
    print("Database created successfully.")
