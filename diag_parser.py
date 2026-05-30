"""Diagnostic: test what the parser extracts from simulated OCR text."""
import sys, logging
logging.basicConfig(level=logging.INFO)
sys.path.insert(0, '.')
from app import extract_subjects_from_text, normalize_grade, looks_like_subject_code, GRADE_POINTS

# Simulate what OCR likely reads from the 3-column table
test_cases = [
    ("3-col with O",   "05 CB3491 A+ 05 CCS334 A 05 CCS352 A 05 CS3501 A 05 CS3551 B+ 05 CS3591 A 05 MX3083 O 05 SB8026 O"),
    ("3-col with 0",   "05 CB3491 A+ 05 CCS334 A 05 CCS352 A 05 CS3501 A 05 CS3551 B+ 05 CS3591 A 05 MX3083 0 05 SB8026 0"),
    ("header+inline",  "Subject Code Grade CB3491 A+ CCS334 A CCS352 A CS3501 A CS3551 B+ CS3591 A MX3083 O SB8026 O"),
]

for label, text in test_cases:
    print(f"\n{'='*60}")
    print(f"Test: {label}")
    results = extract_subjects_from_text(text, [])
    codes = [r["code"] for r in results]
    print(f"Found {len(results)} subjects: {codes}")

# Also check normalize_grade and looks_like_subject_code directly
print("\n--- normalize_grade checks ---")
for tok in ["O", "0", "A+", "A", "B+", "B", "AT", "BT"]:
    print(f"  normalize_grade({tok!r}) = {normalize_grade(tok)!r}  in GRADE_POINTS: {normalize_grade(tok) in GRADE_POINTS}")

print("\n--- looks_like_subject_code checks ---")
for tok in ["MX3083", "SB8026", "CB3491", "05", "CCS334"]:
    print(f"  looks_like_subject_code({tok!r}) = {looks_like_subject_code(tok)}")
