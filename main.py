import sqlite3
from fastapi import FastAPI

app = FastAPI(title = "Job Match Assistant")


def get_conn():
    conn = sqlite3.connect("jobs.db")
    conn.row_factory = sqlite3.Row # rows behave like dictionaries
    return conn

@app.get("/")
def home():
    return {"message": "Job Match Assistant is running"}

@app.get("/jobs")
def list_jobs(limit: int = 10):
    conn = get_conn()
    rows = conn.execute(
        "SELECT id, title, company, location, url FROM jobs LIMIT ?", (limit,)
    ).fetchall()
    conn.close()
    return [dict(r) for r in rows]

@app.get("/applications")
def list_applications():
    conn = get_conn()
    rows = conn.execute("""
        SELECT applications.id, jobs.title, jobs.company, applications.status
        FROM applications 
        JOIN jobs ON applications.job_id = jobs.id
    """).fetchall()
    conn.close()
    return [dict(r) for r in rows]