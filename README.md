# GradeTrack — AI-Powered CGPA Calculator

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=flat-square&logo=python)
![Flask](https://img.shields.io/badge/Flask-2.3+-black?style=flat-square&logo=flask)
![MySQL](https://img.shields.io/badge/MySQL-8.0+-orange?style=flat-square&logo=mysql)
![Tesseract](https://img.shields.io/badge/Tesseract-OCR-green?style=flat-square)

> Upload your semester report card → AI extracts grades via OCR → Track your CGPA across all semesters with a live trend chart.

---

## ✨ Features

| Feature | Description |
|---|---|
| 📸 **OCR Scanning** | Tesseract OCR + multi-step image preprocessing (grayscale, upscale, sharpen, threshold) |
| 🧠 **Fuzzy Code Matching** | Matches OCR-extracted codes to DB subjects via digit-sequence matching |
| ✏️ **Grade Editing** | Review and correct OCR output before calculation |
| 📈 **CGPA History** | Multi-semester tracking with running CGPA calculation |
| 📊 **Chart.js Trends** | Dual-line GPA/CGPA chart across all semesters |
| 🔐 **Secure Auth** | bcrypt-hashed passwords, session-based authentication |
| 👤 **User Registration** | Student profiles with register number, department |

---

## 🛠️ Tech Stack

- **Backend:** Python 3.10+, Flask 2.3
- **Database:** MySQL 8.0 with connection pooling
- **OCR:** Tesseract OCR + Pillow image processing
- **Frontend:** Vanilla CSS (dark glassmorphism theme), Chart.js 4
- **Auth:** Werkzeug `generate_password_hash` / `check_password_hash`
- **Config:** python-dotenv

---

## 🚀 Setup & Installation

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/gradetrack.git
cd gradetrack
```

### 2. Install Python Dependencies
```bash
pip install -r requirements.txt
```

### 3. Install Tesseract OCR
- **Windows:** Download from https://github.com/UB-Mannheim/tesseract/wiki
- **Linux:** `sudo apt install tesseract-ocr`
- **macOS:** `brew install tesseract`

### 4. Configure Environment
```bash
cp .env.example .env
# Edit .env with your DB credentials and Tesseract path
```

### 5. Set Up the Database
```bash
mysql -u root -p < db_config.sql
```

### 6. Run the Application
```bash
python app.py
```

Open [http://localhost:5000](http://localhost:5000)

---

## 📁 Project Structure

```
cgpa_system/
├── app.py                 # Main Flask application
├── db_config.sql          # Database schema + subject data
├── requirements.txt       # Python dependencies
├── .env.example           # Environment variable template
├── static/
│   └── style.css          # Premium dark CSS theme
└── templates/
    ├── base.html          # Shared layout (navbar, flash, footer)
    ├── index.html         # Landing page
    ├── login.html         # Login form
    ├── register.html      # Registration form
    ├── dashboard.html     # User dashboard with stats
    ├── upload.html        # Drag-and-drop file upload
    ├── extracted_text.html# Grade review & correction
    ├── result.html        # GPA result with breakdown
    └── history.html       # CGPA history + Chart.js trend
```

---

## 🔑 Environment Variables

| Variable | Description | Default |
|---|---|---|
| `SECRET_KEY` | Flask session secret | *(required)* |
| `DB_HOST` | MySQL host | `localhost` |
| `DB_USER` | MySQL username | `root` |
| `DB_PASSWORD` | MySQL password | *(required)* |
| `DB_NAME` | Database name | `cgpa_system` |
| `TESSERACT_PATH` | Path to Tesseract executable | Windows default |
| `FLASK_DEBUG` | Enable debug mode | `False` |

---

## 🎯 How It Works

```
Student uploads report card image
         ↓
Image Preprocessing Pipeline
  • Grayscale conversion
  • 2× upscaling (LANCZOS)
  • Noise reduction (MedianFilter)
  • Edge enhancement + Sharpening
  • Contrast boost (2.0×)
  • Binary thresholding (180px)
         ↓
Tesseract OCR (--oem 3 --psm 6)
         ↓
Fuzzy Subject Code Matching
  • Extract digit sequences from OCR tokens
  • Match last 4 digits against DB subjects
         ↓
Student Reviews & Corrects Grades
         ↓
Weighted GPA Calculation
  GPA = Σ(credits × grade_points) / Σ(credits)
         ↓
Result saved → CGPA history updated
```

---

## 📊 Grade Point System (Anna University)

| Grade | Points | Description |
|---|---|---|
| O | 10 | Outstanding |
| A+ | 9 | Excellent |
| A | 8 | Very Good |
| B+ | 7 | Good |
| B | 6 | Above Average |
| C | 5 | Average |
| RA/U/W/AB | 0 | Fail / Absent |

---

## 📄 License

MIT License. See [LICENSE](LICENSE) for details.
