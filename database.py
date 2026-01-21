import sqlite3

def init_db():
    conn = sqlite3.connect("learning.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            skill TEXT,
            goal TEXT
        )
    """)
    conn.commit()
    conn.close()

def save_user(name, skill, goal):
    conn = sqlite3.connect("learning.db")
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO users (name, skill, goal) VALUES (?, ?, ?)",
        (name, skill, goal)
    )
    conn.commit()
    conn.close()
