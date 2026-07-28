from fastapi import (
    APIRouter,
    Depends,
    File,
    UploadFile,
)
from sqlalchemy.orm import Session

from app.database.database import get_db

from app.schemas.disease_prediction import (
    DiseasePredictionResponse,
)

from app.services.disease_detection_service import (
    predict_disease_for_farm,
)

router = APIRouter(
    prefix="/disease-detection",
    tags=["Disease Detection AI"],
)


@router.post(
    "/farm/{farm_id}",
    response_model=DiseasePredictionResponse,
)
def predict_disease(
    farm_id: int,
    image: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    return predict_disease_for_farm(
        db=db,
        farm_id=farm_id,
        image=image,
    )