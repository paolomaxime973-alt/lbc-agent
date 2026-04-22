import sqlite3

DB_PATH = "listings.db"

def init_db() -> None:
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS listings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            external_id TEXT NOT NULL UNIQUE,
            title TEXT NOT NULL,
            price TEXT,
            url TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()

def is_new_listing(external_id: str) -> bool:
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute(
        "SELECT 1 FROM listings WHERE external_id = ? LIMIT 1",
        (external_id,)
    )
    row = cur.fetchone()
    conn.close()

    return row is None

def save_listing(listing: dict) -> None:
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("""
        INSERT OR IGNORE INTO listings (external_id, title, price, url)
        VALUES (?, ?, ?, ?)
    """, (
        listing["external_id"],
        listing["title"],
        listing.get("price"),
        listing["url"]
    ))

    conn.commit()
    conn.close()