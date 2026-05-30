import mysql.connector
from dotenv import load_dotenv
import os

load_dotenv()
db = mysql.connector.connect(
    host=os.getenv('DB_HOST', 'localhost'),
    user=os.getenv('DB_USER', 'root'),
    password=os.getenv('DB_PASSWORD', ''),
    database=os.getenv('DB_NAME', 'cgpa_system')
)
cursor = db.cursor()
cursor.execute("SELECT subject_code, subject_name, credits FROM subjects WHERE subject_code IN ('BS3171', 'CY3151', 'GE3151', 'GE3152', 'GE3171', 'GE3172', 'HS3152', 'MA3151', 'PH3151')")
print('Current DB Subjects:')
for row in cursor.fetchall():
    print(f"{row[0]}: {row[1]} ({row[2]} credits)")
