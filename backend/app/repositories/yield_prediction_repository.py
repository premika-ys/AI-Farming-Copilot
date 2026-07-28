from sqlalchemy.orm import Session

from app.models.yield_prediction import YieldPrediction


def create_yield_prediction(
    db: Session,
    farm_id: int,
    crop_name: str,
    predicted_yield: float,
):
    prediction = YieldPrediction(
        farm_id=farm_id,
        crop_name=crop_name,
        predicted_yield=predicted_yield,
        confidence=0.99,
        model_version="Random Forest v1",
    )

    db.add(prediction)
    db.commit()
    db.refresh(prediction)

    return prediction