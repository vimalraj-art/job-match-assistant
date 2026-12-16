import os
import sqlite3
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash")

with open("resume.txt", encoding="utf-8") as f:
    resume = f.read()

search = input("Part of the job title or company name: ")

conn = sqlite3.connect("jobs.db")
row = conn.execute(
    "SELECT title, company, description FROM jobs "
    "WHERE title LIKE ? OR company LIKE ? LIMIT 1",
    (f"%{search}%", f"%{search}%"),
).fetchone()

if row is None:
    print("No job found. Try another word.")
    raise SystemExit

title, company, description = row
print(f"\nWriting for: {title} at {company}\n")

prompt = f"""You are helping a fresher apply for a job.

Resume:
{resume}

JOB: {title} at {company}
JOB DESCRIPTION:
{description}

Write:
1. A cover letter of under 200 words.
2. Three skills the job wants that the resume does NOT show (skill gaps).

Rules: use only facts from the resume. Do not invent experience,
degrees, or years of work. Keep the tone honest and simple."""

response = client.models.generate_content(
    model=MODEL,
    contents=prompt,
    config=types.GenerateContentConfig(max_output_tokens=4000),
)
print(response.text)
print("\nFinish reason:", response.candidates[0].finish_reason)