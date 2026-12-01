
from pydantic import BaseModel, Field
class ChatRequest(BaseModel):
    session_id: str
    message: str
class ChatResponse(BaseModel):
    reply: str
    history: list[str]
class StudentIn(BaseModel):
    name: str
    marks: float = Field(ge=0, le=100)
