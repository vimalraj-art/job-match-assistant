from fetch_jobs import fetch_jobs
from db import create_table, save_jobs

QUERIES = [
    "AI engineer fresher",
    "GenAI developer",
    "machine learning engineer junior",
    "LLM engineer",
    "python AI developer",]

create_table()
total = 0
for q in QUERIES:
    jobs = fetch_jobs(query=q, country="in", pages=1)
    save_jobs(jobs)
    total += len(jobs)
    print(f"{q}: {len(jobs)} jobs")

print(f"Fetched {total} jobs in total.")