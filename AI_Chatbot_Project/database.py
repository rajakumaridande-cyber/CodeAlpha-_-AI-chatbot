import sqlite3


DATABASE = "chat_history.db"


def create_database():

    conn = sqlite3.connect(DATABASE)

    cursor = conn.cursor()

    cursor.execute("""

    CREATE TABLE IF NOT EXISTS chat_history(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        user_message TEXT,

        bot_reply TEXT,

        chat_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP

    )

    """)

    conn.commit()

    conn.close()


def save_chat(user, bot):

    conn = sqlite3.connect(DATABASE)

    cursor = conn.cursor()

    cursor.execute("""

    INSERT INTO chat_history

    (user_message, bot_reply)

    VALUES (?,?)

    """,(user, bot))

    conn.commit()

    conn.close()


def get_chat_history():

    conn = sqlite3.connect(DATABASE)

    cursor = conn.cursor()

    cursor.execute("""

    SELECT *

    FROM chat_history

    ORDER BY id DESC

    """)

    chats = cursor.fetchall()

    conn.close()

    return chats