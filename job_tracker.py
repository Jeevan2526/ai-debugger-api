import sqlite3
from datetime import datetime

# 1. Connect to Database (Creates file if not exists)
conn = sqlite3.connect("my_jobs.db")
cursor = conn.cursor()

# 2. Create Table (Schema Design)
cursor.execute("""
CREATE TABLE IF NOT EXISTS applications (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    company TEXT NOT NULL,
    position TEXT NOT NULL,
    status TEXT DEFAULT 'Applied',
    date_applied TEXT
)
""")
conn.commit()

def add_application(company, position):
    """Adds a new job to the database."""
    date = datetime.now().strftime("%Y-%m-%d")

    # ⚠️ SECURITY TIP: Never use f-strings in SQL! Use '?' placeholders.
    cursor.execute("INSERT INTO applications (company, position, date_applied) VALUES (?, ?, ?)",
                   (company, position, date))
    conn.commit()
    print(f"✅ Saved: {position} at {company}")

# --- NEW FUNCTION ADDED HERE ---
def update_status(job_id, new_status):
    """Updates the status of a specific job application."""
    # SQL Command: UPDATE applications SET status = ? WHERE id = ?
    # Parameters tuple must be (new_status, job_id)
    cursor.execute("UPDATE applications SET status = ? WHERE id = ?", (new_status, job_id))

    if cursor.rowcount > 0:
        conn.commit()
        print(f"🔄 Updated ID {job_id} status to: '{new_status}'")
    else:
        print(f"⚠️ Application ID {job_id} not found for update.")
# -------------------------------

def show_jobs():
    """Fetches and displays all jobs."""
    # We fetch by ID descending to see the most recent jobs first for testing
    cursor.execute("SELECT * FROM applications ORDER BY id DESC")
    rows = cursor.fetchall()

    print("\n--- YOUR JOB APPLICATIONS ---")
    if not rows:
        print("No applications found.")
    for row in rows:
        # row is a tuple: (id, company, position, status, date)
        print(f"[{row[0]}] {row[1]} - {row[2]} ({row[3]})")
    print("-----------------------------\n")

def delete_job(job_id):
    """Deletes an application from the database based on its ID."""
    # Ensure job_id is treated as a tuple for the parameterized query
    cursor.execute("DELETE FROM applications WHERE id = ?", (job_id,))

    # Check if any row was actually deleted before committing
    if cursor.rowcount > 0:
        conn.commit()
        print(f"❌ Deleted application with ID: {job_id}")
    else:
        print(f"⚠️ Application ID {job_id} not found.")

# --- TEST IT ---
if __name__ == "__main__":
    # Clear table for consistent testing IDs
    cursor.execute("DELETE FROM applications")
    conn.commit()

    print("--- Initial Setup ---")
    add_application("Google", "AI Engineer") # This will be ID 1
    add_application("Microsoft", "Data Scientist") # This will be ID 2
    show_jobs()

    print("--- Testing Update Function ---")
    # Change job 1 status
    update_status(1, "Interviewing")
    # Change job 2 status
    update_status(2, "Rejected")

    show_jobs()

    print("--- Testing Delete Function ---")
    delete_job(1)
    show_jobs()

    conn.close()