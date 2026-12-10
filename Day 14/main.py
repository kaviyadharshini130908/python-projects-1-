
import os
from pathlib import Path
import joblib
import pandas as pd
from dotenv import load_dotenv
from fastapi import FastAPI
from pydantic import BaseModel, Field
from google import genai
model_path = Path(__file__).resolve().parent.parent / "Day 11" / "model.joblib"
model = joblib.load(model_path)

env_path = Path(__file__).resolve().parent.parent / "Day 13" / ".env"
load_dotenv(env_path)

api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key) if api_key else None

class_names = ["setosa", "versicolor", "virginica"]

app = FastAPI(title="ML + LLM Combined API")

class IrisInput(BaseModel):
    sepal_length: float = Field(gt=0)
    sepal_width: float = Field(gt=0)
    petal_length: float = Field(gt=0)
    petal_width: float = Field(gt=0)


@app.get("/")
def home():
    return {
        "message": "ML + LLM API is running"
    }


@app.post("/predict")
def predict(data: IrisInput):

    input_data = pd.DataFrame([{
        "sepal_length": data.sepal_length,
        "sepal_width": data.sepal_width,
        "petal_length": data.petal_length,
        "petal_width": data.petal_width
    }])

    prediction = int(model.predict(input_data)[0])
    probabilities = model.predict_proba(input_data)[0]

    flower_name = class_names[prediction]
    confidence = float(max(probabilities))
    explanation = (
        f"The ML model predicts {flower_name} "
        f"with {confidence:.2%} confidence."
    )
    if client:
        try:
            prompt = f"""
            You are a helpful AI assistant.

            The ML model predicted: {flower_name}
            Confidence: {confidence:.2%}

            Explain this prediction in simple English.
            Do not change the model prediction.
            Do not invent additional facts.
            """

            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt
            )

            if response.text:
                explanation = response.text
        except Exception:
            pass
    return {
        "prediction": flower_name,
        "confidence": round(confidence, 4),
        "explanation": explanation
    }