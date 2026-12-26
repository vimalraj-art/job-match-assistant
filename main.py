import re
import os
from fastapi import HTTPException
from pydantic import BaseModel
import sqlite3
from fastapi import FastAPI

app = FastAPI(title = "Job Match Assistant")


def get_conn():
    conn = sqlite3.connect("jobs.db")
    conn.row_factory = sqlite3.Row # rows behave like dictionaries
    return conn
from fetch_jobs import fetch_jobs
from db import create_table, save_jobs


def init_data():
    create_table()
    conn = get_conn()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            job_id TEXT,
            status TEXT
        )
    """)
    conn.commit()
    count = conn.execute("SELECT COUNT(*) FROM jobs").fetchone()[0]
    conn.close()
    if count == 0:
        try:
            for q in ["AI engineer fresher", "GenAI developer", "LLM engineer"]:
                save_jobs(fetch_jobs(query=q, country="in", pages=1))
        except Exception as e:
            print("Could not fetch jobs:", e)


init_data()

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

MY_SKILLS = [
    "python", "llm", "langchain", "gemini", "openai", "nlp",
    "machine learning", "generative ai", "prompt engineering",
    "sql", "git", "fastapi",
]
SKIP_WORDS = ["senior", "sr.", "lead", "principal", "manager", "architect", "head"]


@app.get("/matches")
def matches(limit: int = 10):
    conn = get_conn()
    rows = conn.execute(
        "SELECT id, title, company, description, url FROM jobs"
    ).fetchall()
    conn.close()

    results = []
    seen = set()
    for r in rows:
        title = r["title"].lower()
        if any(word in title for word in SKIP_WORDS):
            continue
        key = (title, r["company"].lower())
        if key in seen:
            continue
        seen.add(key)
        text = r["description"].lower()
        found = [
            s for s in MY_SKILLS
            if re.search(r"\b" + re.escape(s) + r"\b", text)
        ]
        results.append({
            "score": len(found),
            "title": r["title"],
            "company": r["company"],
            "matched_skills": found,
            "url": r["url"],
        })

    results.sort(key=lambda x: x["score"], reverse=True)
    return results[:limit]

class NewApplication(BaseModel):
    job_id: str
    status: str = "applied"


@app.post("/applications")
def add_application(app_data: NewApplication):
    conn = get_conn()
    job = conn.execute(
        "SELECT id FROM jobs WHERE id = ?", (app_data.job_id,)
    ).fetchone()
    if os.getenv("ENABLE_WRITES", "true") != "true":
        raise HTTPException(status_code=403, detail="Writes are disabled on this server")
    if job is None:
        conn.close()
        raise HTTPException(status_code=404, detail="Job not found")
    conn.execute(
        "INSERT INTO applications (job_id, status) VALUES (?, ?)",
        (app_data.job_id, app_data.status),
    )
    conn.commit()
    conn.close()
    return {"message": "Saved"}