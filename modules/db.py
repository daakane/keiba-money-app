import sqlite3


def create_table():

    conn = sqlite3.connect("keiba.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS bets (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        date TEXT,
        race_place TEXT,
        race_no INTEGER,
        race_name TEXT,
        distance INTEGER,
        surface TEXT,
        race_class TEXT,
        bet_type TEXT,
        selection TEXT,
        amount INTEGER,
        return_amount INTEGER
    )
    """)

    conn.commit()
    conn.close()