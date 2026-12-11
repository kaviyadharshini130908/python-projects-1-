
from pathlib import Path
import joblib
from sklearn.datasets import load_iris

MODEL_PATH = (
    Path(__file__).resolve().parents[2]
    / "Day 11"
    / "model.joblib"
)

model = joblib.load(MODEL_PATH)

iris = load_iris()
class_names = iris.target_names


def predict_iris(sepal_length, sepal_width, petal_length, petal_width):

    features = [[
        sepal_length,
        sepal_width,
        petal_length,
        petal_width
    ]]

    prediction = model.predict(features)[0]
    probabilities = model.predict_proba(features)[0]

    if isinstance(prediction, str):
        prediction_name = prediction
    else:
        prediction_name = class_names[int(prediction)]

    confidence = float(max(probabilities))

    return {
        "prediction": str(prediction_name),
        "confidence": round(confidence, 4)
    }
