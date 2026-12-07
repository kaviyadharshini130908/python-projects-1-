
from contextlib import asynccontextmanager
from pathlib import Path
import joblib
from fastapi import FastAPI
from schemas import IrisInput
MODEL_VERSION = "1.0.0"
@asynccontextmanager
async def lifespan(app: FastAPI):
    model_path = Path(__file__).with_name("model.joblib")
    app.state.model = joblib.load(model_path)
    print("ML Model loaded successfully!")
    yield
    print("FastAPI application stopped.")
app = FastAPI(
    title="Iris Prediction API",
    version=MODEL_VERSION,
    lifespan=lifespan
)
@app.get("/")
def home():
    return {
        "message": "Iris Prediction API is running",
        "model_version": MODEL_VERSION
    }
@app.post("/predict")
def predict(data: IrisInput):
    features = [[
        data.sepal_length,
        data.sepal_width,
        data.petal_length,
        data.petal_width
    ]]
    model = app.state.model
    prediction = int(model.predict(features)[0])
    probabilities = model.predict_proba(features)[0]
    class_names = ["setosa", "versicolor", "virginica"]
    confidence = round(float(max(probabilities)), 3)
    return {
        "prediction": prediction,
        "flower_name": class_names[prediction],
        "confidence": confidence,
        "model_version": MODEL_VERSION
    }
