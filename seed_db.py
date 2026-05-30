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

subjects = [
    # Semester 1
    ('IP3151', 'Induction Programme', 0.0),
    ('HS3152', 'Professional English - I', 3.0),
    ('MA3151', 'Matrices and Calculus', 4.0),
    ('PH3151', 'Engineering Physics', 3.0),
    ('CY3151', 'Engineering Chemistry', 3.0),
    ('GE3151', 'Problem Solving and Python Programming', 3.0),
    ('GE3152', 'Heritage of Tamils', 1.0),
    ('GE3171', 'Problem Solving and Python Programming Laboratory', 2.0),
    ('BS3171', 'Physics and Chemistry Laboratory', 2.0),
    ('GE3172', 'English Laboratory', 1.0),

    # Semester 2
    ('HS3252', 'Professional English - II', 2.0),
    ('MA3251', 'Statistics and Numerical Methods', 4.0),
    ('PH3256', 'Physics for Information Science', 3.0),
    ('BE3251', 'Basic Electrical and Electronics Engineering', 3.0),
    ('GE3251', 'Engineering Graphics', 4.0),
    ('CS3251', 'Programming in C', 3.0),
    ('GE3252', 'Tamils and Technology', 1.0),
    ('GE3271', 'Engineering Practices Laboratory', 2.0),
    ('CS3271', 'Programming in C Laboratory', 2.0),
    ('GE3272', 'Communication Laboratory', 2.0),

    # Semester 3
    ('MA3354', 'Discrete Mathematics', 4.0),
    ('CS3351', 'Digital Principles and Computer Organization', 4.0),
    ('CS3352', 'Foundations of Data Science', 3.0),
    ('CS3301', 'Data Structures', 3.0),
    ('CS3391', 'Object Oriented Programming', 3.0),
    ('CS3311', 'Data Structures Laboratory', 1.5),
    ('CS3381', 'Object Oriented Programming Laboratory', 1.5),
    ('CS3361', 'Data Science Laboratory', 2.0),
    ('GE3361', 'Professional Development', 1.0),

    # Semester 4
    ('CS3452', 'Theory of Computation', 3.0),
    ('CS3491', 'Artificial Intelligence and Machine Learning', 4.0),
    ('CS3492', 'Database Management Systems', 3.0),
    ('CS3401', 'Algorithms', 4.0),
    ('CS3451', 'Introduction to Operating Systems', 3.0),
    ('GE3451', 'Environmental Sciences and Sustainability', 2.0),
    ('CS3461', 'Operating Systems Laboratory', 1.5),
    ('CS3481', 'Database Management Systems Laboratory', 1.5),

    # Semester 5
    ('CS3591', 'Computer Networks', 4.0),
    ('CS3501', 'Compiler Design', 4.0),
    ('CB3491', 'Cryptography and Cyber Security', 3.0),
    ('CS3551', 'Distributed Computing', 3.0),

    # Semester 6
    ('CCS356', 'Object Oriented Software Engineering', 4.0),
    ('CS3691', 'Embedded Systems and IoT', 4.0),

    # Semester 7
    ('GE3791', 'Human Values and Ethics', 2.0),
    ('CS3711', 'Summer internship', 2.0),

    # Semester 8
    ('CS3811', 'Project Work/Internship', 10.0),

    # Electives / Open Electives (From Image)
    ('GE3751', 'Principles of Management', 3.0),
    ('GE3752', 'Total Quality Management', 3.0),
    ('GE3753', 'Engineering Economics and Financial Accounting', 3.0),
    ('GE3754', 'Human Resource Management', 3.0),
    ('GE3755', 'Knowledge Management', 3.0),
    ('GE3792', 'Industrial Management', 3.0),
    
    # Keeping old known electives
    ('CCS334', 'Big Data Analytics', 3.0),
    ('CCS352', 'Multimedia And Animation', 4.0),
    ('SB8026', 'Robotic Automation', 2.0),
    ('MX3083', 'Film Appreciation', 1.0)
]

for code, name, credits in subjects:
    cursor.execute("""
        INSERT INTO subjects (subject_code, subject_name, credits) 
        VALUES (%s, %s, %s)
        ON DUPLICATE KEY UPDATE 
            subject_name = VALUES(subject_name), 
            credits = VALUES(credits)
    """, (code, name, credits))

db.commit()
print(f"Successfully inserted/updated {len(subjects)} subjects for all 8 semesters.")
cursor.close()
db.close()
