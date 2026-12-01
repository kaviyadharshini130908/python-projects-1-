
from fastapi import FastAPI, HTTPException
app = FastAPI()
students = {
    1: "Priya",
    2: "Dharshini"
}
@app.get("/students/{student_id}")
def get_student(student_id: int):
    if student_id not in students:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )
    return {
        "student_id": student_id,
        "name": students[student_id]
    }
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8001)
