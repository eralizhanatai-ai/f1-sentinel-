import sqlite3 
from datetime import datetime, timedelta 

def init_db():
    conn = sqlite3.connect("sentinel.db")
    conn.execute("CREATE TABLE IF NOT EXISTS " 
"events(user TEXT, timestamp TEXT, source TEXT, severity TEXT, message TEXT)")
    conn.commit()
    conn.close()

def insert_event(event):
    conn = sqlite3.connect("sentinel.db")
    conn.execute("INSERT INTO events VALUES (?, ?, ?, ?, ?)",
                 (event.user, event.timestamp, event.source, event.severity.value, event.message))
    conn.commit()
    conn.close()

def get_events():
    conn = sqlite3.connect("sentinel.db")
    rows = conn.execute("SELECT * FROM events").fetchall()
    conn.close()
    return rows 


def cleanup_old_events(days_info):
    conn = sqlite3.connect("sentinel.db")
    limit = (datetime.now() - timedelta(days=days_info)).strftime("%Y-%m-%d %H:%M:%S")
    conn.execute("DELETE FROM events WHERE timestamp < ? AND severity = ?", (limit, "info"))
    conn.commit()
    conn.close()
