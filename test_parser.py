import cv2
import numpy as np
import easyocr
import re
from app import extract_subjects_from_text, get_all_subjects, get_db, preprocess_image

def test(path):
    print(f"Reading {path}")
    processed = preprocess_image(path)
    reader = easyocr.Reader(['en'], gpu=False)
    results = reader.readtext(processed)
    text = " ".join([res[1] for res in results])
    text = re.sub(r'\s+', ' ', text.strip())
    print("OCR TEXT:", text)
    
    db = get_db()
    cursor = db.cursor()
    all_subjects = get_all_subjects(cursor)
    db.close()
    
    subjects = extract_subjects_from_text(text, all_subjects)
    print("PARSED SUBJECTS:")
    for s in subjects:
        print(s)

test('uploads/3.jpeg')
