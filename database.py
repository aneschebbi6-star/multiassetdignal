import sqlite3
from datetime import datetime

def init_db():
    conn = sqlite3.connect("signals.db")
    conn.execute("""CREATE TABLE IF NOT EXISTS signals (
        id INTEGER PRIMARY KEY, asset TEXT,
        rsi REAL, macd REAL, signal TEXT, timestamp TEXT
    )""")
    conn.commit(); conn.close()

def save_signal(asset, rsi, macd, signal):
    conn = sqlite3.connect("signals.db")
    conn.execute("INSERT INTO signals VALUES (NULL,?,?,?,?,?)",
        (asset, rsi, macd, signal, datetime.now().isoformat()))
    conn.commit(); conn.close()