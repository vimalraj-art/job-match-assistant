import re
import sqlite3

# Edit this list: only include skills you genuinely have
MY_SKILLS = [
    "python", "llm", "langchain", "gemini", "openai", "nlp",
    "machine learning", "generative ai", "prompt engineering",
    "sql", "git",
]

SKIP_WORDS = ["senior", "sr.", "lead", "principal", "manager", "architect", "head"]

def find_skills(description, skills):
    text = description.lower()
    found = []
    for skill in skills:
        if re.search(r"\b" + re.escape(skill) + r"\b", text):
            found.append(skill)
    return found

conn = sqlite3.connect("jobs.db")
rows = conn.execute("SELECT title, company, description, url FROM jobs").fetchall()

results = []
seen = set()
for title, company, description, url in rows:
    if any(word in title.lower() for word in SKIP_WORDS):
        continue
    key = (title.lower(), company.lower())
    if key in seen:
        continue
    seen.add(key)
    found = find_skills(description, MY_SKILLS)
    results.append((len(found), title, company, found, url))

results.sort(reverse=True)

for score, title, company, found, url in results[:15]:
    print(f"{score} skills | {title} | {company}")
    print(f"   matched: {found}")
    print(f"   {url}")