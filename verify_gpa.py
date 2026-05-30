"""
Quick GPA verification script.
Run: python verify_gpa.py
Compares manual calculation against calculate_gpa() output.
"""
import sys
sys.path.insert(0, '.')
from app import calculate_gpa, GRADE_POINTS

# ── Test 1: Your actual report card subjects ──────────────
print("=" * 50)
print("TEST 1: Your Report Card (CB3491, CCS334, ...)")
print("=" * 50)

subjects = [
    {'code': 'CB3491', 'grade': 'A+', 'credits': 3.0},
    {'code': 'CCS334', 'grade': 'A',  'credits': 3.0},
    {'code': 'CCS352', 'grade': 'A',  'credits': 4.0},
    {'code': 'CS3501', 'grade': 'A',  'credits': 4.0},
    {'code': 'CS3551', 'grade': 'B+', 'credits': 3.0},
    {'code': 'CS3591', 'grade': 'A',  'credits': 4.0},
]

# Manual calculation
total_credits = sum(s['credits'] for s in subjects)
total_points  = sum(s['credits'] * GRADE_POINTS[s['grade']] for s in subjects)
expected_gpa  = round(total_points / total_credits, 2)

# Function output
actual_gpa = calculate_gpa(subjects)

print(f"\n{'Subject':<10} {'Grade':<5} {'Pts':<5} {'Credits':<8} {'Weighted'}")
print("-" * 45)
for s in subjects:
    wp = s['credits'] * GRADE_POINTS[s['grade']]
    print(f"{s['code']:<10} {s['grade']:<5} {GRADE_POINTS[s['grade']]:<5} {s['credits']:<8} {wp}")
print("-" * 45)
print(f"{'TOTAL':<10} {'':5} {'':5} {total_credits:<8} {total_points}")
print(f"\nExpected GPA : {total_points} / {total_credits} = {expected_gpa}")
print(f"calculate_gpa: {actual_gpa}")
print(f"Status       : {'PASS' if expected_gpa == actual_gpa else 'FAIL'}")

# ── Test 2: Perfect score ─────────────────────────────────
print("\n" + "=" * 50)
print("TEST 2: All O grades (should be 10.0)")
print("=" * 50)
perfect = [{'code': f'SUB{i}', 'grade': 'O', 'credits': 3.0} for i in range(5)]
result = calculate_gpa(perfect)
print(f"Result: {result}  |  Status: {'PASS' if result == 10.0 else 'FAIL'}")

# ── Test 3: All fails ─────────────────────────────────────
print("\n" + "=" * 50)
print("TEST 3: All RA grades (should be 0.0)")
print("=" * 50)
failed = [{'code': f'SUB{i}', 'grade': 'RA', 'credits': 3.0} for i in range(5)]
result = calculate_gpa(failed)
print(f"Result: {result}  |  Status: {'PASS' if result == 0.0 else 'FAIL'}")

# ── Test 4: Mixed valid/invalid credits ───────────────────
print("\n" + "=" * 50)
print("TEST 4: One subject with Unknown credits (should skip it)")
print("=" * 50)
mixed = [
    {'code': 'S1', 'grade': 'O',  'credits': 4.0},
    {'code': 'S2', 'grade': 'A+', 'credits': 'Unknown'},  # should be skipped
]
result = calculate_gpa(mixed)
expected = round(4.0 * 10 / 4.0, 2)  # only S1 counts
print(f"Result: {result}  |  Expected: {expected}  |  Status: {'PASS' if result == expected else 'FAIL'}")

print("\nAll tests complete.")
