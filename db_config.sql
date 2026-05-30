-- GradeTrack CGPA System — Full Database Schema
-- Run this to set up your database from scratch

CREATE DATABASE IF NOT EXISTS cgpa_system CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE cgpa_system;

-- =========================================================
-- Students Table (with hashed passwords + profile fields)
-- =========================================================
CREATE TABLE IF NOT EXISTS students (
    id            INT AUTO_INCREMENT PRIMARY KEY,
    name          VARCHAR(100)  NOT NULL,
    email         VARCHAR(255)  NOT NULL UNIQUE,
    register_no   VARCHAR(30)   NOT NULL UNIQUE,
    department    VARCHAR(100)  NOT NULL DEFAULT 'Computer Science Engineering',
    password      VARCHAR(255)  NOT NULL,  -- bcrypt hashed
    created_at    DATETIME      NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- =========================================================
-- Subjects Table
-- =========================================================
CREATE TABLE IF NOT EXISTS subjects (
    id            INT AUTO_INCREMENT PRIMARY KEY,
    subject_code  VARCHAR(20)   NOT NULL UNIQUE,
    subject_name  VARCHAR(255)  NOT NULL,
    credits       DECIMAL(3,1)  NOT NULL
);

-- =========================================================
-- Semester Results Table  (NEW — core of CGPA tracking)
-- =========================================================
CREATE TABLE IF NOT EXISTS semester_results (
    id            INT AUTO_INCREMENT PRIMARY KEY,
    student_id    INT           NOT NULL,
    semester_no   INT           NOT NULL,          -- 1 to 8
    semester_name VARCHAR(50)   NOT NULL DEFAULT '',  -- e.g. "Semester 1"
    gpa           DECIMAL(4,2)  NOT NULL,
    total_credits DECIMAL(5,1)  NOT NULL,
    created_at    DATETIME      NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE,
    UNIQUE KEY uq_student_semester (student_id, semester_no)
);

-- =========================================================
-- Subject Data  (Anna University CSE curriculum)
-- =========================================================
INSERT IGNORE INTO subjects (subject_code, subject_name, credits) VALUES
-- Semester 1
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

-- Semester 2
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

-- Semester 3
('MA3354', 'Discrete Mathematics', 4.0),
('CS3351', 'Digital Principles and Computer Organization', 4.0),
('CS3352', 'Foundations of Data Science', 3.0),
('CS3301', 'Data Structures', 3.0),
('CS3391', 'Object Oriented Programming', 3.0),
('CS3311', 'Data Structures Laboratory', 1.5),
('CS3381', 'Object Oriented Programming Laboratory', 1.5),
('CS3361', 'Data Science Laboratory', 2.0),
('GE3361', 'Professional Development', 1.0),

-- Semester 4
('CS3452', 'Theory of Computation', 3.0),
('CS3491', 'Artificial Intelligence and Machine Learning', 4.0),
('CS3492', 'Database Management Systems', 3.0),
('CS3401', 'Algorithms', 4.0),
('CS3451', 'Introduction to Operating Systems', 3.0),
('GE3451', 'Environmental Sciences and Sustainability', 2.0),
('CS3461', 'Operating Systems Laboratory', 1.5),
('CS3481', 'Database Management Systems Laboratory', 1.5),

-- Semester 5
('CS3591', 'Computer Networks', 4.0),
('CS3501', 'Compiler Design', 4.0),
('CB3491', 'Cryptography and Cyber Security', 3.0),
('CS3551', 'Distributed Computing', 3.0),


-- Semester 6
('CCS356', 'Object Oriented Software Engineering', 4.0),
('CS3691', 'Embedded Systems and IoT', 4.0),

-- Semester 7
('GE3791', 'Human Values and Ethics', 2.0),
('CS3711', 'Summer internship', 2.0),

-- Semester 8
('CS3811', 'Project Work/Internship', 10.0),

-- Electives
('GE3751', 'Principles of Management', 3.0),
('GE3752', 'Total Quality Management', 3.0),
('GE3753', 'Engineering Economics and Financial Accounting', 3.0),
('GE3754', 'Human Resource Management', 3.0),
('GE3755', 'Knowledge Management', 3.0),
('GE3792', 'Industrial Management', 3.0),
('CCS334', 'Big Data Analytics', 3.0),
('CCS352', 'Multimedia And Animation', 4.0),
('SB8026', 'Robotic Automation', 2.0),
('MX3083', 'Film Appreciation', 1.0);
