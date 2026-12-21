import sqlite3

conn = sqlite3.connect("jobs.db")
conn.execute("""
CREATE TABLE IF NOT EXISTS applications (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    job_id TEXT,
    status TEXT
)
""")

def add_application():
    term = input("Search for job title or company: ")
    jobs = conn.execute(
        "SELECT id, title, company FROM jobs "
        "WHERE title LIKE ? OR company LIKE ? LIMIT 5",
        (f"%{term}%", f"%{term}%"),
    ).fetchall()
    if not jobs:
        print("No jobs found.")
        return
    for i, (job_id, title, company) in enumerate(jobs, start=1):
        print(f"{i}. {title} | {company}")
    choice = int(input("Pick a number: "))
    job_id = jobs[choice - 1][0]
    exists = conn.execute(
        "SELECT 1 FROM applications WHERE job_id = ?", (job_id,)
    ).fetchone()
    if exists:
        print("Already tracked.")
        return
    conn.execute(
        "INSERT INTO applications (job_id, status) VALUES (?, 'applied')",
        (job_id,),
    )
    conn.commit()
    print("Saved.")


def list_applications():
    rows = conn.execute("""
        SELECT applications.id, jobs.title, applications.status
        FROM applications 
        JOIN jobs ON applications.job_id = jobs.id
        ORDER BY applications.id
    """).fetchall()
    for row in rows:
        print(row)

def update_status():
    list_applications()
    app_id = int(input("Application id: "))
    status = input("New status (applied/interview/rejected/offer) ")
    conn.execute(
        "UPDATE applications SET status = ? WHERE id = ?", (status, app_id)
    )
    conn.commit()
    print("updated.")

while True:
    print("\n1) Add 2) List 3) Update status 4) Quit")
    option = input("Choose: ")
    if option == "1":
        add_application()
    elif option == "2":
        list_applications()
    elif option == "3":
        update_status()
    elif option == "4":
        break
    