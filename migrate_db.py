"""
Migration script — safely adds missing columns to the students table
and creates the semester_results table if it doesn't exist.
Run once: python migrate_db.py
"""
import mysql.connector
from dotenv import load_dotenv
import os

load_dotenv()

db = mysql.connector.connect(
    host=os.environ.get('DB_HOST', 'localhost'),
    user=os.environ.get('DB_USER', 'root'),
    password=os.environ.get('DB_PASSWORD', ''),
    database=os.environ.get('DB_NAME', 'cgpa_system'),
)
cursor = db.cursor()

# --- Helper: check if column exists ---
def column_exists(table, column):
    cursor.execute("""
        SELECT COUNT(*) FROM information_schema.columns
        WHERE table_schema = %s AND table_name = %s AND column_name = %s
    """, (os.environ.get('DB_NAME', 'cgpa_system'), table, column))
    return cursor.fetchone()[0] > 0

print("[*] Running database migration...")

# Add 'name' column
if not column_exists('students', 'name'):
    cursor.execute("ALTER TABLE students ADD COLUMN name VARCHAR(100) NOT NULL DEFAULT 'Student' AFTER id")
    print("  [+] Added column: name")
else:
    print("  [=] Column already exists: name")

# Add 'register_no' column
if not column_exists('students', 'register_no'):
    cursor.execute("ALTER TABLE students ADD COLUMN register_no VARCHAR(30) NOT NULL DEFAULT '' AFTER name")
    print("  [+] Added column: register_no")
else:
    print("  [=] Column already exists: register_no")

# Add 'department' column
if not column_exists('students', 'department'):
    cursor.execute("ALTER TABLE students ADD COLUMN department VARCHAR(100) NOT NULL DEFAULT 'Computer Science Engineering' AFTER register_no")
    print("  [+] Added column: department")
else:
    print("  [=] Column already exists: department")

# Add 'created_at' to students
if not column_exists('students', 'created_at'):
    cursor.execute("ALTER TABLE students ADD COLUMN created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP AFTER password")
    print("  [+] Added column: created_at")
else:
    print("  [=] Column already exists: created_at")

# Create semester_results table
cursor.execute("""
    CREATE TABLE IF NOT EXISTS semester_results (
        id            INT AUTO_INCREMENT PRIMARY KEY,
        student_id    INT           NOT NULL,
        semester_no   INT           NOT NULL,
        semester_name VARCHAR(50)   NOT NULL DEFAULT '',
        gpa           DECIMAL(4,2)  NOT NULL,
        total_credits DECIMAL(5,1)  NOT NULL,
        created_at    DATETIME      NOT NULL DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE,
        UNIQUE KEY uq_student_semester (student_id, semester_no)
    )
""")
print("  [+] Table semester_results: ready")

db.commit()
db.close()
print("\n[DONE] Migration complete! You can now register and log in.")
