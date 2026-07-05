import sqlite3
from firebase_db import save_scan_cloud

DB_NAME = "scan_history.db"


def create_database():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS scan_history(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            folder TEXT,
            duplicate_count INTEGER,
            scan_date TEXT
        )
    """)

    conn.commit()
    conn.close()


def save_scan(folder, duplicate_count):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO scan_history(folder, duplicate_count, scan_date)
        VALUES(
            ?,
            ?,
            datetime('now','localtime')
        )
    """, (folder, duplicate_count))

    conn.commit()
    conn.close()

    # Save to Firebase Cloud
    save_scan_cloud(
        folder,
        duplicate_count,
        0
    )


def get_history():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM scan_history
        ORDER BY id DESC
    """)

    data = cursor.fetchall()

    conn.close()

    return data