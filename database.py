import sqlite3
from datetime import datetime


DB_PATH = "analizler.db"


def db_baglanti():
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS analizler (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tarih TEXT,
            mod TEXT,
            gonderici TEXT,
            metin TEXT,
            risk_skoru REAL,
            durum TEXT,
            bulgu_sayisi INTEGER
        )
    """)
    conn.commit()
    return conn


def kaydet(mod: str, gonderici: str, metin: str, risk: float, durum: str, bulgu_sayisi: int):
    try:
        conn = db_baglanti()
        conn.execute(
            "INSERT INTO analizler VALUES (NULL,?,?,?,?,?,?,?)",
            (datetime.now().strftime("%Y-%m-%d %H:%M"), mod, gonderici, metin[:120], risk, durum, bulgu_sayisi)
        )
        conn.commit()
        conn.close()
    except Exception:
        pass


def gecmis_getir(limit: int = 30):
    try:
        conn = db_baglanti()
        rows = conn.execute(
            "SELECT tarih, mod, risk_skoru, durum, metin FROM analizler ORDER BY id DESC LIMIT ?",
            (limit,)
        ).fetchall()
        conn.close()
        return rows
    except Exception:
        return []


def gecmis_temizle():
    try:
        conn = db_baglanti()
        conn.execute("DELETE FROM analizler")
        conn.commit()
        conn.close()
        return True
    except Exception:
        return False