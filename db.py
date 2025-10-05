import sqlite3
from datetime import datetime
from typing import Dict, List

DB_PATH = "tariffai.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("""CREATE TABLE IF NOT EXISTS classifications (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        description TEXT,
        gtip TEXT,
        gir TEXT,
        gerekce TEXT,
        aciklama TEXT,
        guven REAL,
        timestamp TEXT
    )""")
    conn.commit()
    conn.close()

def save_classification(result: Dict):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("""INSERT INTO classifications
        (description, gtip, gir, gerekce, aciklama, guven, timestamp)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        result.get("description"),
        result.get("gtip"),
        result.get("gir"),
        result.get("gerekce"),
        result.get("aciklama"),
        result.get("guven"),
        datetime.now().isoformat(timespec='seconds')
    ))
    conn.commit()
    conn.close()

def get_recent(limit: int = 20) -> List[Dict]:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()
    cur.execute("SELECT * FROM classifications ORDER BY id DESC LIMIT ?", (limit,))
    rows = cur.fetchall()
    conn.close()
    return [dict(row) for row in rows]
