
from fastapi import APIRouter, HTTPException
from db import get_history
router = APIRouter()
@router.get("/history")
def history():
    try:
        records = get_history()
        return {
            "total": len(records),
            "history": records
        }
    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )
