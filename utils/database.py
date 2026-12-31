import sqlite3
def get_connection():
    connection = sqlite3.connect("users.db")
    connection.execute("PRAGMA foreign_keys = ON")
    return connection

def initialize_database():
    conn = get_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY,
            username TEXT NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS quiz_sessions (
            quiz_id INTEGER PRIMARY KEY,
            user_id INTEGER NOT NULL,
            difficulty TEXT NOT NULL,
            topic TEXT NOT NULL,
            score INTEGER NOT NULL,
            total INTEGER NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS question_attempts (
            attempt_id INTEGER PRIMARY KEY,
            quiz_id INTEGER NOT NULL,
            vocabulary_id TEXT NOT NULL,
            method TEXT NOT NULL,
            correct INTEGER NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (quiz_id) REFERENCES quiz_sessions(quiz_id),
            CHECK (correct IN (0, 1))       
        )
    """)
    conn.commit()
    conn.close()

def create_user(username):
    conn = get_connection()
    cursor = conn.execute(
    "INSERT INTO users (username) VALUES (?)",
    (username,)


    )

    user_id = cursor.lastrowid

    conn.commit()
    conn.close()

    return user_id

def get_user(user_id):
    conn = get_connection()

    cursor = conn.execute(

        "SELECT * FROM users where user_id = ?",
        (user_id,)
    )
    
    user = cursor.fetchone()
    conn.close()

    return user

def get_all_users():
    conn = get_connection()

    cursor = conn.execute(

        "SELECT * FROM users"
    )
   

    users = cursor.fetchall()
    conn.close()
    return users
    
def update_username(user_id, new_username):
    conn = get_connection()
    cursor = conn.execute(
        """
        UPDATE users
        SET username = ?
        WHERE user_id = ?
        """,
        (new_username, user_id,)
    )
    conn.commit()
    updated = cursor.rowcount > 0
    conn.close()
    
    return updated


def delete_user(user_id):
    conn = get_connection()
    cursor = conn.execute(
        "DELETE FROM users WHERE user_id = ?", (user_id,)
    )
    conn.commit()
    deleted = cursor.rowcount > 0
    conn.close()
    return deleted

if __name__=="__main__":
    initialize_database()

    user_id = create_user("TestUser")

    print(get_user(user_id))
    print(update_username(user_id, "UpdatedUser"))

    print(get_user(user_id))
    print(delete_user(user_id))

    print(get_user(user_id))
    print(delete_user(user_id))