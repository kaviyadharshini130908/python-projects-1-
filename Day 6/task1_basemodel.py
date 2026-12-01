
from pydantic import BaseModel
class Student(BaseModel):
    name: str
    age: int
    department: str
student = Student(
    name="Priya",
    age=20,
    department="AIML"
)
print(student)
print(student.name)
print(student.age)
print(student.department)
