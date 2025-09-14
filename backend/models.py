import sqlite3

def init_db():
    conn = sqlite3.connect("resumes.db")
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS resumes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        filename TEXT,
        uploaded_at TEXT,
        name TEXT,
        email TEXT,
        phone TEXT,
        extracted_data TEXT,
        llm_analysis TEXT
    )
    """)
    conn.commit()
    conn.close()