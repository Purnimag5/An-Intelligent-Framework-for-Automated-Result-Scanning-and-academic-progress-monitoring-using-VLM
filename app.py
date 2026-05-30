"""
GradeTrack — CGPA Calculator System
Flask backend with OCR-powered report card scanning,
multi-semester CGPA tracking, and secure authentication.
"""

from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
import mysql.connector
import os
import pytesseract
import re
from PIL import Image, ImageEnhance, ImageFilter
from werkzeug.utils import secure_filename
from werkzeug.security import generate_password_hash, check_password_hash
from dotenv import load_dotenv
import logging
from functools import wraps
from datetime import datetime

load_dotenv()

# ── App Setup ─────────────────────────────────────────────
app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'change-this-in-production')
app.config['UPLOAD_FOLDER'] = os.path.join(os.path.dirname(__file__), 'uploads')
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024   # 16 MB

ALLOWED_EXTENSIONS = {'jpg', 'jpeg', 'png'}

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s'
)
logger = logging.getLogger(__name__)

os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

pytesseract.pytesseract.tesseract_cmd = os.environ.get(
    'TESSERACT_PATH',
    r'C:\Program Files\Tesseract-OCR\tesseract.exe'
)

@app.context_processor
def inject_now():
    return {'now': datetime.now()}


# ── Grade Points ──────────────────────────────────────────
GRADE_POINTS = {
    'O': 10, 'A+': 9, 'A': 8, 'B+': 7, 'B': 6,
    'C': 5,  'RA': 0, 'U': 0, 'W': 0,  'AB': 0,
}

# ── Database Helper ───────────────────────────────────────
def get_db():
    """Return a fresh, auto-committing MySQL connection."""
    try:
        return mysql.connector.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER', 'root'),
            password=os.environ.get('DB_PASSWORD', ''),
            database=os.environ.get('DB_NAME', 'cgpa_system'),
            buffered=True,
        )
    except mysql.connector.Error as e:
        logger.error(f"DB connection failed: {e}")
        return None

# ── Auth Decorator ────────────────────────────────────────
def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if 'student_id' not in session:
            flash('Please log in to access this page.', 'warning')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated

# ── OCR Helpers ───────────────────────────────────────────
def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


import cv2
import numpy as np
import google.generativeai as genai
import json

# Configure Gemini API
genai.configure(api_key=os.environ.get("GEMINI_API_KEY"))

def extract_subjects_with_gemini(image_path):
    """
    Uses Gemini 1.5 Flash to look at the image and extract subjects/grades.
    Returns a list of dicts: [{'code': '...', 'grade': '...'}, ...]
    """
    if not os.environ.get("GEMINI_API_KEY"):
        logger.error("GEMINI_API_KEY not found in environment.")
        return []

    try:
        model = genai.GenerativeModel('gemini-flash-latest')
        
        # Load the image
        with Image.open(image_path) as img:
            if img.mode != 'RGB':
                img = img.convert('RGB')
            
            prompt = """
            Extract all subject codes and grades from this academic result screenshot. 
            Return them as a raw JSON list of objects with 'code' and 'grade' keys. 
            Example format: [{"code": "CS3301", "grade": "A+"}, {"code": "GE3151", "grade": "O"}]
            Rules:
            - Capture every single subject code listed.
            - If a grade is missing or unreadable, set "grade" to "".
            - Return ONLY the raw JSON list. No markdown, no backticks, no text.
            """
            
            response = model.generate_content([prompt, img])
            
            if not response.text:
                logger.error("Gemini returned an empty response. It might be blocked by safety filters.")
                return []
                
            raw_json = response.text.strip()
            logger.info(f"Raw Gemini response: {raw_json}")

            # Handle markdown wrapping if Gemini includes it
            if raw_json.startswith('```json'):
                raw_json = raw_json[7:-3].strip()
            elif raw_json.startswith('```'):
                raw_json = raw_json[3:-3].strip()
            
            try:
                extracted = json.loads(raw_json)
                logger.info(f"Gemini extracted {len(extracted)} subjects.")
                return extracted
            except json.JSONDecodeError as je:
                logger.error(f"Failed to parse Gemini JSON: {je}. Raw text: {raw_json}")
                return []

    except Exception as e:
        logger.error(f"Gemini API Error: {e}")
        return []


def get_all_subjects(cursor):
    """Fetch all subjects from DB as a list of tuples."""
    cursor.execute("SELECT subject_code, subject_name, credits FROM subjects")
    return cursor.fetchall()


def match_subject_code(code, all_subjects):
    """Find a subject in all_subjects that matches 'code'."""
    code = re.sub(r'[^A-Z0-9]', '', code.upper())
    for db_code, name, credits in all_subjects:
        clean_db_code = re.sub(r'[^A-Z0-9]', '', db_code.upper())
        if code == clean_db_code:
            return {'code': db_code, 'name': name, 'credits': credits}
    return None


def normalize_grade(raw):
    """Normalize raw token to a valid grade."""
    g = raw.upper().strip()
    # Gemini is usually accurate, but we keep basic mapping just in case
    if g in ('0', 'OO', 'Q'): return 'O'
    return g


def calculate_gpa(subjects):
    """Calculate weighted GPA from list of subject dicts."""
    total_credits = 0.0
    total_points = 0.0
    for s in subjects:
        try:
            credits = float(s.get('credits', 0))
            grade = s.get('grade', '')
            if grade not in GRADE_POINTS or credits == 0:
                continue
            total_credits += credits
            total_points += credits * GRADE_POINTS[grade]
        except (ValueError, TypeError):
            continue
    return round(total_points / total_credits, 2) if total_credits > 0 else 0.0


# ── Routes ────────────────────────────────────────────────

@app.route('/')
def index():
    if 'student_id' in session:
        return redirect(url_for('dashboard'))
    return render_template('index.html')


@app.route('/register', methods=['GET', 'POST'])
def register():
    if 'student_id' in session:
        return redirect(url_for('dashboard'))

    if request.method == 'POST':
        name        = request.form.get('name', '').strip()
        email       = request.form.get('email', '').strip().lower()
        register_no = request.form.get('register_no', '').strip().upper()
        department  = request.form.get('department', '').strip()
        password    = request.form.get('password', '')
        confirm     = request.form.get('confirm_password', '')

        if not all([name, email, register_no, department, password]):
            flash('All fields are required.', 'danger')
            return render_template('register.html')
        if password != confirm:
            flash('Passwords do not match.', 'danger')
            return render_template('register.html')
        if len(password) < 6:
            flash('Password must be at least 6 characters.', 'danger')
            return render_template('register.html')

        db = get_db()
        if not db:
            flash('Database unavailable. Please try again later.', 'danger')
            return render_template('register.html')

        try:
            cursor = db.cursor()
            cursor.execute("SELECT id FROM students WHERE email = %s OR register_no = %s",
                           (email, register_no))
            if cursor.fetchone():
                flash('Email or Register Number already exists. Please log in.', 'warning')
                return redirect(url_for('login'))

            hashed_pw = generate_password_hash(password)
            cursor.execute(
                "INSERT INTO students (name, email, register_no, department, password) "
                "VALUES (%s, %s, %s, %s, %s)",
                (name, email, register_no, department, hashed_pw)
            )
            db.commit()
            flash('Account created! Please log in.', 'success')
            return redirect(url_for('login'))
        except mysql.connector.Error as e:
            logger.error(f"Registration error: {e}")
            flash('An error occurred. Please try again.', 'danger')
        finally:
            db.close()

    return render_template('register.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if 'student_id' in session:
        return redirect(url_for('dashboard'))

    if request.method == 'POST':
        email    = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')

        db = get_db()
        if not db:
            flash('Database unavailable. Please try again later.', 'danger')
            return render_template('login.html')

        try:
            cursor = db.cursor(dictionary=True)
            cursor.execute("SELECT * FROM students WHERE email = %s", (email,))
            user = cursor.fetchone()

            if user and check_password_hash(user['password'], password):
                session['student_id']    = user['id']
                session['student_name']  = user['name']
                session['student_email'] = user['email']
                session['register_no']   = user['register_no']
                session['department']    = user['department']
                flash(f"Welcome back, {user['name']}!", 'success')
                return redirect(url_for('dashboard'))
            else:
                flash('Invalid email or password.', 'danger')
        except mysql.connector.Error as e:
            logger.error(f"Login error: {e}")
            flash('An error occurred. Please try again.', 'danger')
        finally:
            db.close()

    return render_template('login.html')


@app.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out successfully.', 'info')
    return redirect(url_for('index'))


@app.route('/dashboard')
@login_required
def dashboard():
    db = get_db()
    stats = {'total_semesters': 0, 'latest_gpa': 0.0, 'cgpa': 0.0, 'total_credits': 0}
    recent_results = []

    if db:
        try:
            cursor = db.cursor(dictionary=True)
            cursor.execute(
                "SELECT * FROM semester_results WHERE student_id = %s ORDER BY semester_no DESC",
                (session['student_id'],)
            )
            results = cursor.fetchall()
            if results:
                stats['total_semesters'] = len(results)
                stats['latest_gpa']      = float(results[0]['gpa'])
                stats['total_credits']   = sum(float(r['total_credits']) for r in results)
                total_pts = sum(float(r['total_credits']) * float(r['gpa']) for r in results)
                total_cr  = sum(float(r['total_credits']) for r in results)
                stats['cgpa'] = round(total_pts / total_cr, 2) if total_cr > 0 else 0.0
                recent_results = results[:3]
        except mysql.connector.Error as e:
            logger.error(f"Dashboard error: {e}")
        finally:
            db.close()

    return render_template('dashboard.html', stats=stats, recent_results=recent_results)


@app.route('/upload', methods=['GET', 'POST'])
@login_required
def upload():
    if request.method == 'POST':
        if 'file' not in request.files or request.files['file'].filename == '':
            flash('No file selected.', 'danger')
            return redirect(request.url)

        file = request.files['file']
        if not allowed_file(file.filename):
            flash('Only JPG, JPEG, and PNG images are supported.', 'danger')
            return redirect(request.url)

        filename  = secure_filename(file.filename)
        filepath  = os.path.join(app.config['UPLOAD_FOLDER'], filename)

        try:
            file.save(filepath)
            
            # Use Gemini for Extraction
            extracted_json = extract_subjects_with_gemini(filepath)

            if not extracted_json:
                flash('AI could not extract text. Please ensure the image is clear.', 'danger')
                return redirect(request.url)

            # Map Gemini results to Database Subjects
            db = get_db()
            subjects = []
            if db:
                try:
                    cursor = db.cursor()
                    all_subjects = get_all_subjects(cursor)
                    for item in extracted_json:
                        code = item.get('code', '').strip().upper()
                        grade = item.get('grade', '').strip().upper()
                        
                        matched = match_subject_code(code, all_subjects)
                        subjects.append({
                            'code': matched['code'] if matched else code,
                            'name': matched['name'] if matched else 'Unknown Subject',
                            'grade': grade,
                            'credits': matched['credits'] if matched else 'Unknown',
                        })
                finally:
                    db.close()

            session['extracted_subjects'] = subjects
            return redirect(url_for('edit_grades'))

        except Exception as e:
            logger.error(f"Upload error: {e}")
            flash('Processing failed. Please try again.', 'danger')
            return redirect(request.url)

        finally:
            if os.path.exists(filepath):
                try: os.remove(filepath)
                except: pass

    return render_template('upload.html')


@app.route('/edit', methods=['GET'])
@login_required
def edit_grades():
    subjects = session.get('extracted_subjects', [])
    if not subjects:
        flash('No extracted data found. Please upload your report card.', 'warning')
        return redirect(url_for('upload'))

    return render_template('extracted_text.html',
                           extracted_subjects=subjects,
                           grade_points=GRADE_POINTS)


@app.route('/result', methods=['POST'])
@login_required
def result():
    semester_no   = request.form.get('semester_no', '').strip()
    semester_name = request.form.get('semester_name', f'Semester {semester_no}').strip()

    db = get_db()
    updated_subjects = []
    
    # We will look for form fields named code_X, grade_X, credits_X, name_X
    # Find all indices X submitted in the form
    indices = set()
    for key in request.form.keys():
        if key.startswith('code_'):
            indices.add(key.split('_')[1])
            
    if not indices:
        flash('No subjects were submitted. Please try again.', 'danger')
        return redirect(url_for('upload'))

    for idx in sorted(list(indices), key=lambda x: int(x) if x.isdigit() else 999):
        code = request.form.get(f'code_{idx}', '').strip().upper()
        if not code:
            continue
            
        name = request.form.get(f'name_{idx}', 'Unknown Subject').strip()
        grade = request.form.get(f'grade_{idx}', '').strip().upper()
        
        if grade not in GRADE_POINTS:
            continue

        form_credits = request.form.get(f'credits_{idx}', '').strip()
        if form_credits:
            try:
                credits = float(form_credits)
            except ValueError:
                credits = 'Unknown'
        else:
            credits = 'Unknown'

        # Only query DB if the name is unknown (to auto-fill it)
        if db and name == 'Unknown Subject':
            try:
                cursor = db.cursor()
                cursor.execute("SELECT subject_name, credits FROM subjects WHERE subject_code = %s", (code,))
                row = cursor.fetchone()
                if row:
                    name = row[0]
                    # If user didn't enter credits, we can fallback to DB
                    if credits == 0 or credits == 'Unknown':
                        credits = float(row[1])
            except Exception:
                pass

        if credits == 'Unknown':
            credits = 0.0

        updated_subjects.append({
            'code': code,
            'name': name,
            'grade': grade,
            'credits': credits
        })


    if not updated_subjects:
        flash('No valid subjects with grades were submitted.', 'danger')
        return redirect(url_for('upload'))

    gpa = calculate_gpa(updated_subjects)
    total_credits = sum(float(s['credits']) for s in updated_subjects if s['grade'] in GRADE_POINTS)

    # Save result to history
    saved = False
    if db and semester_no:
        try:
            cursor = db.cursor()
            cursor.execute(
                """INSERT INTO semester_results
                       (student_id, semester_no, semester_name, gpa, total_credits)
                   VALUES (%s, %s, %s, %s, %s)
                   ON DUPLICATE KEY UPDATE
                       gpa=VALUES(gpa), total_credits=VALUES(total_credits),
                       semester_name=VALUES(semester_name)""",
                (session['student_id'], semester_no, semester_name, gpa, total_credits)
            )
            db.commit()
            saved = True
            flash('Result saved to your academic history!', 'success')
        except mysql.connector.Error as e:
            logger.error(f"Save result error: {e}")
            flash('Could not save result to history.', 'warning')
        finally:
            db.close()
    elif db:
        db.close()

    session.pop('extracted_text', None)
    session.pop('extracted_subjects', None)

    return render_template('result.html',
                           subjects=updated_subjects,
                           gpa=gpa,
                           grade_points=GRADE_POINTS,
                           total_credits=total_credits,
                           semester_name=semester_name,
                           saved=saved)


@app.route('/history')
@login_required
def history():
    db = get_db()
    results = []
    cgpa    = 0.0

    if db:
        try:
            cursor = db.cursor(dictionary=True)
            cursor.execute(
                "SELECT * FROM semester_results WHERE student_id = %s ORDER BY semester_no ASC",
                (session['student_id'],)
            )
            results = cursor.fetchall()
            if results:
                total_pts = sum(float(r['total_credits']) * float(r['gpa']) for r in results)
                total_cr  = sum(float(r['total_credits']) for r in results)
                cgpa = round(total_pts / total_cr, 2) if total_cr > 0 else 0.0
        except mysql.connector.Error as e:
            logger.error(f"History fetch error: {e}")
        finally:
            db.close()

    return render_template('history.html', results=results, cgpa=cgpa)


@app.route('/api/history-data')
@login_required
def history_data():
    """JSON endpoint consumed by Chart.js on the history page."""
    db = get_db()
    data = {'labels': [], 'gpas': [], 'cgpas': []}

    if db:
        try:
            cursor = db.cursor(dictionary=True)
            cursor.execute(
                "SELECT * FROM semester_results WHERE student_id = %s ORDER BY semester_no ASC",
                (session['student_id'],)
            )
            results = cursor.fetchall()
            cumulative_pts, cumulative_cr = 0.0, 0.0
            for r in results:
                label = r['semester_name'] or f"Sem {r['semester_no']}"
                data['labels'].append(label)
                data['gpas'].append(float(r['gpa']))
                cumulative_pts += float(r['total_credits']) * float(r['gpa'])
                cumulative_cr  += float(r['total_credits'])
                cgpa = round(cumulative_pts / cumulative_cr, 2) if cumulative_cr > 0 else 0.0
                data['cgpas'].append(cgpa)
        except mysql.connector.Error as e:
            logger.error(f"History API error: {e}")
        finally:
            db.close()

    return jsonify(data)


# ── Entry Point ───────────────────────────────────────────
if __name__ == '__main__':
    app.run(debug=os.environ.get('FLASK_DEBUG', 'False').lower() == 'true')
