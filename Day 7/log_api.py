
import logging
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s"
)
logger = logging.getLogger(__name__)
app = FastAPI(title="Logging API")
students = {
    1: {"id": 1, "name": "Arun", "marks": 85},
    2: {"id": 2, "name": "Priya", "marks": 90}
}
@app.get("/")
def home():
    logger.info("Home endpoint accessed")
    return {"message": "API is running"}
@app.get("/students/{student_id}")
def get_student(student_id: int):
    logger.info("Searching for student ID: %s", student_id)
    student = students.get(student_id)
    if student is None:
        logger.warning("Student ID %s not found", student_id)
        raise HTTPException(
            status_code=404,
            detail="Student not found. Please check the ID."
        )
    logger.info("Student found")
    return student
@app.exception_handler(Exception)
async def handle_unexpected_error(
    request: Request,
    exc: Exception
):
    logger.error(
        "Unexpected error at %s",
        request.url.path,
        exc_info=True
    )
    return JSONResponse(
        status_code=500,
        content={
            "detail": "Something went wrong. Please try again later."
        }
    )
