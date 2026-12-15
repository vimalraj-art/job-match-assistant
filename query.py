import sqlite3

conn = sqlite3.connect("jobs.db")
rows = conn.execute("SELECT title, company FROM jobs WHERE company LIKE '%Infosys%'"
                    ).fetchall()
for row in rows:
    print(row)