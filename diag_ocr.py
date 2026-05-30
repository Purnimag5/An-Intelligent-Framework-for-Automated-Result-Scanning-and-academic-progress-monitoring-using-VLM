"""
Run OCR directly on the uploaded image and print exact raw output.
Usage: python diag_ocr.py path/to/your/image.jpg
"""
import sys, os
sys.path.insert(0, '.')
from dotenv import load_dotenv
load_dotenv()
import pytesseract
from PIL import Image, ImageEnhance, ImageFilter
from app import preprocess_image, extract_subjects_from_text

pytesseract.pytesseract.tesseract_cmd = os.environ.get(
    'TESSERACT_PATH', r'C:\Program Files\Tesseract-OCR\tesseract.exe')

if len(sys.argv) < 2:
    # look for any jpg/png in uploads folder
    upload_dir = os.path.join(os.path.dirname(__file__), 'uploads')
    images = [f for f in os.listdir(upload_dir) if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
    if not images:
        print("Usage: python diag_ocr.py <image_path>")
        sys.exit(1)
    image_path = os.path.join(upload_dir, images[0])
    print(f"Auto-detected: {image_path}")
else:
    image_path = sys.argv[1]

print(f"\n[1] Running OCR on: {image_path}")
processed = preprocess_image(image_path)

configs = [
    ('PSM 6', r'--oem 3 --psm 6'),
    ('PSM 4', r'--oem 3 --psm 4'),
    ('PSM 11', r'--oem 3 --psm 11'),
    ('PSM 3', r'--oem 3 --psm 3'),
]

best_text = ''
for name, cfg in configs:
    with Image.open(processed) as img:
        img_copy = img.copy()
    raw_text = pytesseract.image_to_string(img_copy, config=cfg, lang='eng')
    text = " ".join(raw_text.split())
    print(f"\n[{name}] (len={len(text)}):\n{repr(text)}\n")
    if len(text) > len(best_text):
        best_text = text

print(f"\n[BEST TEXT]: {repr(best_text)}")
print(f"\n[WORDS]: {best_text.split()}")
print(f"\n[PARSER RESULT]:")
results = extract_subjects_from_text(best_text, [])
for r in results:
    print(f"  {r['code']}  grade={r['grade']}  credits={r['credits']}")
