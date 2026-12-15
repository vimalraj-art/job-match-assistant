import sqlite3

DB_FILE = "jobs.db"

def get_connection():
    return sqlite3.connect(DB_FILE)

def create_table():
    conn = get_connection()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS jobs (
            id TEXT PRIMARY KEY,
            title TEXT,
            company TEXT,
            location TEXT,
            description TEXT,
            url TEXT,
            created TEXT
        )
    ''')
    conn.commit()
    conn.close()

def save_jobs(jobs):
    conn = get_connection()
    for j in jobs:
        conn.execute(
            "INSERT OR IGNORE INTO jobs VALUES(?,?,?,?,?,?,?)",
            (
                str(j['id']),
                j['title'],
                j['company']['display_name'],
                j['location']['display_name'],
                j['description'],
                j['redirect_url'],
                j['created']
            ),
        )
    conn.commit()
    conn.close()