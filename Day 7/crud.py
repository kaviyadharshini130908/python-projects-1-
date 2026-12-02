
import sqlite3
from pathlib import Path
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
app = FastAPI(title="Student CRUD API")
DB_PATH = Path(__file__).resolve().parent.parent / "students.db"
class Student(BaseModel):
    name: str
    marks: int = Field(ge=0, le=100)
def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection
@app.post("/students", status_code=201)
def create_student(student: Student):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        "INSERT INTO students (name, marks) VALUES (?, ?)",
        (student.name, student.marks)
    )
    connection.commit()
    student_id = cursor.lastrowid
    connection.close()
    return {"message": "Student created", "id": student_id}
@app.get("/students")
def get_students():
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM students")
    students = [dict(row) for row in cursor.fetchall()]
    connection.close()
    return students
@app.get("/students/{student_id}")
def get_student(student_id: int):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    )
    student = cursor.fetchone()
    connection.close()
    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )
    return dict(student)
@app.put("/students/{student_id}")
def update_student(student_id: int, student: Student):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        "UPDATE students SET name = ?, marks = ? WHERE id = ?",
        (student.name, student.marks, student_id)
    )
    connection.commit()
    updated = cursor.rowcount
    connection.close()
    if updated == 0:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )
    return {"message": "Student updated"}
@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )
    connection.commit()
    deleted = cursor.rowcount
    connection.close()
    if deleted == 0:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )
    return {"message": "Student deleted"}
