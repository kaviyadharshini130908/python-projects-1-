
from pathlib import Path
from fastapi import FastAPI, Depends
from pydantic import BaseModel, ConfigDict
from sqlalchemy import create_engine, String, Integer, select
from sqlalchemy.orm import (
    DeclarativeBase,
    Mapped,
    mapped_column,
    sessionmaker,
    Session
)
DB_PATH = Path(__file__).resolve().parent / "session_students.db"
engine = create_engine(
    f"sqlite:///{DB_PATH}",
    connect_args={"check_same_thread": False}
)
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)
class Base(DeclarativeBase):
    pass
class Student(Base):
    __tablename__ = "students"
    id: Mapped[int] = mapped_column(
        Integer, primary_key=True
    )
    name: Mapped[str] = mapped_column(String)
    marks: Mapped[int] = mapped_column(Integer)
Base.metadata.create_all(bind=engine)
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
class StudentIn(BaseModel):
    name: str
    marks: int
class StudentOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    name: str
    marks: int
app = FastAPI(title="Database Session API")
@app.post("/students", response_model=StudentOut)
def create_student(
    student: StudentIn,
    db: Session = Depends(get_db)
):
    new_student = Student(
        name=student.name,
        marks=student.marks
    )
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return new_student
@app.get("/students", response_model=list[StudentOut])
def get_students(db: Session = Depends(get_db)):
    students = db.scalars(
        select(Student)
    ).all()

    return students
