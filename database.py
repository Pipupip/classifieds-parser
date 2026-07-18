import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "parsed_items.db")


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS seen (
            id TEXT PRIMARY KEY,
            title TEXT,
            price TEXT,
            link TEXT,
            seen_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()


def is_seen(item_id: str) -> bool:
    conn = get_connection()
    cur = conn.execute("SELECT 1 FROM seen WHERE id = ?", (item_id,))
    result = cur.fetchone() is not None
    conn.close()
    return result


def mark_seen(item_id: str, title: str, price: str, link: str):
    conn = get_connection()
    conn.execute(
        "INSERT OR IGNORE INTO seen (id, title, price, link) VALUES (?, ?, ?, ?)",
        (item_id, title, price, link),
    )
    conn.commit()
    conn.close()
