
from pathlib import Path
from sqlalchemy import create_engine, String, Integer
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy.orm import sessionmaker
DB_PATH = Path(__file__).resolve().parent / "orm_students.db"
engine = create_engine(
    f"sqlite:///{DB_PATH}"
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
Base.metadata.create_all(engine)
SessionLocal = sessionmaker(bind=engine)
with SessionLocal() as session:
    student = Student(name="Kavi", marks=95)
    session.add(student)
    session.commit()
    students = session.query(Student).all()
    for item in students:
        print(item.id, item.name, item.marks)
