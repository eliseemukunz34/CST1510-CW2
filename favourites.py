import sqlite3

# Add a favourite player
def add_favourite(username, player_name, note):

    connection = sqlite3.connect("users.db")
    cursor = connection.cursor()

    try:
        cursor.execute("""
            INSERT INTO favourites (username, player_name, note)
            VALUES (?, ?, ?)
        """, (username, player_name, note))

        connection.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        connection.close()
        # Read favourite players
def get_favourites(username):

    connection = sqlite3.connect("users.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT player_name, note
        FROM favourites
        WHERE username = ?
    """, (username,))

    favourites = cursor.fetchall()

    connection.close()

    return favourites
# Update favourite player note
def update_favourite(username, player_name, note):

    connection = sqlite3.connect("users.db")
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE favourites
        SET note = ?
        WHERE username = ? AND player_name = ?
    """, (note, username, player_name))

    updated = cursor.rowcount > 0

    connection.commit()
    connection.close()

    return updated
# Delete favourite player
def delete_favourite(username, player_name):

    connection = sqlite3.connect("users.db")
    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM favourites
        WHERE username = ? AND player_name = ?
    """, (username, player_name))

    deleted = cursor.rowcount > 0

    connection.commit()
    connection.close()

    return deleted