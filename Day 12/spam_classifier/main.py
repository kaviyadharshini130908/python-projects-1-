from pathlib import Path
import joblib
from fastapi import FastAPI
from pydantic import BaseModel, Field
model_path = Path(__file__).with_name("spam_model.joblib")
model = joblib.load(model_path)
app = FastAPI(
    title="SMS Spam Classification API",
    version="1.0.0"
)
class MessageInput(BaseModel):
    message: str = Field(min_length=1, max_length=5000)
@app.get("/")
def home():
    return {
        "message": "SMS Spam Classification API is running"
    }
@app.post("/classify-text")
def classify_text(data: MessageInput):
    prediction = model.predict([data.message])[0]
    probabilities = model.predict_proba([data.message])[0]
    confidence = round(float(max(probabilities)), 3)
    complaint_words = [
        "complaint", "poor service",
        "disappointed", "refund", "problem"
    ]
    message_lower = data.message.lower()
    if any(word in message_lower for word in complaint_words):
        category = "Complaint"
    elif prediction == "spam":
        category = "Spam"
    else:
        category = "Normal"
    return {
        "message": data.message,
        "prediction": prediction,
        "category": category,
        "confidence": confidence
    }