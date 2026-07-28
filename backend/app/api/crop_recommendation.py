from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.services.crop_ml import recommend_crop_ml

router = APIRouter(
    prefix="/crop-recommendation",
    tags=["AI Crop Recommendation"],
)


@router.get("/farm/{farm_id}")
async def recommend_crop(
    farm_id: int,
    db: Session = Depends(get_db),
):
    return await recommend_crop_ml(
        db=db,
        farm_id=farm_id,
    )