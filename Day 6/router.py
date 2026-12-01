
from fastapi import FastAPI, APIRouter
app = FastAPI()
student_router = APIRouter()
@student_router.get("/students")
def get_students():
    return ["Priya", "Dharshini"]
@student_router.get("/students/{student_id}")
def get_student(student_id: int):
    return {
        "student_id": student_id,
        "name": "Priya"
    }
app.include_router(student_router)
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8001)
