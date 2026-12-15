import sqlite3
from sentence_transformers import SentenceTransformer, util


SKIP_WORDS = ["senior", "sr.", "lead", "principal", "manager", "architect", "head"]

model = SentenceTransformer('all-MiniLM-L6-v2')

with open("resume.txt", encoding="utf-8") as f:
    resume_text = f.read()

conn = sqlite3.connect("jobs.db")
rows = conn.execute("SELECT title, company, description, url FROM jobs").fetchall()

jobs = []
seen = set()
for title, company, description, url in rows:
    if any(word in title.lower() for word in SKIP_WORDS):
        continue
    key = (title.lower(), company.lower())
    if key in seen:
        continue
    seen.add(key)
    jobs.append((title, company, description, url))

resume_vec = model.encode(resume_text, convert_to_tensor=True)
job_texts = [f"{t}. {d}" for t, c, d, u in jobs]
job_vecs = model.encode(job_texts, convert_to_tensor=True)

scores = util.cos_sim(resume_vec, job_vecs)[0]
ranked = sorted(zip(scores.tolist(), jobs), reverse=True)

for score, (title, company, description, url) in ranked[:10]:
    print(f"{score:.2f} | {title} | {company}")
    print(f"   {url}")