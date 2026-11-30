
import csv
from pathlib import Path
from fastapi import APIRouter
router = APIRouter()
CSV_FILE = Path(__file__).resolve().parent.parent / "clean (1).csv"
def read_students():
    with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return list(reader)
@router.get("/students")
def get_students(dept: str = None):
    students = read_students()
    if dept is None:
        return students
    filtered_students = [
        student for student in students
        if student.get("department", "").lower() == dept.lower()
    ]

    return filtered_students
@router.get("/students/{id}")
def get_student(id: int):
    students = read_students()
    if id < 1 or id > len(students):
        return {"message": "Student not found"}
    return students[id - 1]

