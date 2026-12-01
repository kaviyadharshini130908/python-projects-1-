
from pydantic import BaseModel, Field
from typing import Optional
class Student(BaseModel):
    name: str = Field(min_length=2, max_length=30)
    age: int = Field(ge=18, le=100)
    department: str = "AIML"
    email: Optional[str] = None
student = Student(
    name="Priya",
    age=20
)
print(student)
