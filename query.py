import sqlite3

QUERIES = """
DROP TABLE IF EXISTS applications;

CREATE TABLE applications (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    job_id TEXT,
    status TEXT
);

INSERT INTO applications (job_id, status)
SELECT id, 'applied' FROM jobs WHERE company LIKE '%Infosys%' LIMIT 1;

INSERT INTO applications (job_id, status)
SELECT id, 'interview' FROM jobs WHERE company LIKE '%Capgemini%' LIMIT 1;

SELECT * FROM applications;

SELECT jobs.title, jobs.company, applications.status
FROM applications
JOIN jobs ON applications.job_id = jobs.id;
"""

conn = sqlite3.connect("jobs.db")
for q in QUERIES.split(";"):
    q = q.strip()
    if not q:
        continue
    print("\n>>", q[:60])
    for row in conn.execute(q):
        print(row)
conn.commit()