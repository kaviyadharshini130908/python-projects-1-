
from fastapi import APIRouter
from schemas import StudentIn
router = APIRouter()
students = []
@router.post("/students", status_code=201)
def add_student(student: StudentIn):
    students.append(student)
    return {
        "message": "Student added successfully",
        "student": student
    }
@router.get("/students")
def get_students():
    return students
