# storage.py

import sqlite3

DB_NAME = "storage.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()

    c.execute("""
    CREATE TABLE IF NOT EXISTS jobs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        company TEXT,
        score INTEGER,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        UNIQUE(title, company)
    )
    """)

    conn.commit()
    conn.close()


def save_jobs(jobs):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()

    inserted = 0

    for job in jobs:
        try:
            c.execute(
                "INSERT INTO jobs (title, company, score) VALUES (?, ?, ?)",
                (job["title"], job["company"], job["score"])
            )
            inserted += 1
        except sqlite3.IntegrityError:
            pass

    conn.commit()
    conn.close()

    print(f"New jobs saved: {inserted}")
