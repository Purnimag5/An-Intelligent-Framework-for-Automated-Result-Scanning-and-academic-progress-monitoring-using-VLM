import sys
sys.path.insert(0, '.')
from app import extract_text_tesseract, extract_subjects_from_text, preprocess_image

path = r'uploads\IMG_20250505_110023.jpg'
processed = preprocess_image(path)
print('Extracting text...')
text = extract_text_tesseract(processed)
print(f'BEST TEXT:\n{text}\n')

print('Extracting subjects...')
subjects = extract_subjects_from_text(text, [])
print(f'FOUND {len(subjects)} subjects:')
for s in subjects:
    print(f"  {s['code']} -> {s['grade']}")
