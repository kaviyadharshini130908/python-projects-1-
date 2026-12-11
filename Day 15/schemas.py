
from pydantic import BaseModel, Field
class ChatRequest(BaseModel):
    question: str = Field(min_length=2, max_length=500)
class ChatResponse(BaseModel):
    answer: str
    sources: list[str]
class IrisInput(BaseModel):
    sepal_length: float = Field(gt=0)
    sepal_width: float = Field(gt=0)
    petal_length: float = Field(gt=0)
    petal_width: float = Field(gt=0)
class PredictionResponse(BaseModel):
    prediction: str
    confidence: float
class HealthResponse(BaseModel):
    status: str
    message: str
