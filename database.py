import sqlite3
from datetime import datetime

DB = "attendance.db"

def init_db():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS persons (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT UNIQUE NOT NULL,
        embedding BLOB NOT NULL,
        registered_at TEXT
    )''')
    c.execute('''CREATE TABLE IF NOT EXISTS attendance (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        date TEXT NOT NULL,
        time TEXT NOT NULL,
        status TEXT DEFAULT 'Present'
    )''')
    conn.commit()
    conn.close()

def save_person(name, embedding):
    import numpy as np
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("INSERT OR REPLACE INTO persons (name, embedding, registered_at) VALUES (?,?,?)",
              (name, embedding.tobytes(), datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
    conn.commit()
    conn.close()

def load_all_persons():
    import numpy as np
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("SELECT name, embedding FROM persons")
    rows = c.fetchall()
    conn.close()
    persons = {}
    for name, emb_bytes in rows:
        persons[name] = np.frombuffer(emb_bytes, dtype=np.float32)
    return persons

def mark_attendance(name):
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    today = datetime.now().strftime("%Y-%m-%d")
    now = datetime.now().strftime("%H:%M:%S")
    # Ek din mein ek baar hi mark karo
    c.execute("SELECT id FROM attendance WHERE name=? AND date=?", (name, today))
    if not c.fetchone():
        c.execute("INSERT INTO attendance (name, date, time) VALUES (?,?,?)", (name, today, now))
        conn.commit()
    conn.close()

def get_attendance_df():
    import pandas as pd
    conn = sqlite3.connect(DB)
    df = pd.read_sql("SELECT * FROM attendance ORDER BY date DESC, time DESC", conn)
    conn.close()
    return df

def export_to_excel(path="attendance_report.xlsx"):
    df = get_attendance_df()
    df.to_excel(path, index=False)
    return path