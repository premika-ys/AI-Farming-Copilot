from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.services.yield_ml import predict_crop_yield

router = APIRouter(
    prefix="/yield-prediction",
    tags=["Yield Prediction"],
)


@router.get("/farm/{farm_id}")
async def predict_yield(
    farm_id: int,
    db: Session = Depends(get_db),
):
    return await predict_crop_yield(
        db=db,
        farm_id=farm_id,
    )