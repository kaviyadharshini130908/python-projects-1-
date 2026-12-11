
from fastapi import APIRouter, HTTPException
from schemas import IrisInput, PredictionResponse
from services.ml import predict_iris
router = APIRouter()
@router.post("/predict", response_model=PredictionResponse)
def predict(data: IrisInput):
    try:
        result = predict_iris(
            data.sepal_length,
            data.sepal_width,
            data.petal_length,
            data.petal_width
        )
        return result
    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )
