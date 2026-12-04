# Write a program to create a user-defined module for student marks calculation and use it in another Python program.
from pathlib import Path
import importlib.util

module_code = """def total_marks(marks):
    return sum(marks)

def average_marks(marks):
    return sum(marks) / len(marks) if marks else 0
"""
Path("student_marks.py").write_text(module_code, encoding="utf-8")

spec = importlib.util.spec_from_file_location("student_marks", "student_marks.py")
student_marks = importlib.util.module_from_spec(spec)
spec.loader.exec_module(student_marks)

marks = []
for subject in range(1, 6):
    marks.append(float(input(f"Enter marks for subject {subject}: ")))

print("Total marks:", student_marks.total_marks(marks))
print("Average marks:", student_marks.average_marks(marks))
