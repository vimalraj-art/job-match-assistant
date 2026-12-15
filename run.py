from fetch_jobs import fetch_jobs
from db import create_table, save_jobs

create_table()
jobs = fetch_jobs(query="AI engineer", country="in", pages=2)
save_jobs(jobs)
print(f"Fetched {len(jobs)} jobs and saved them")