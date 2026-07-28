from sqlalchemy.orm import Session

from app.models.disease_prediction import DiseasePrediction


def save_disease_prediction(
    db: Session,
    farm_id: int,
    crop_name: str,
    image_path: str,
    predicted_disease: str,
    confidence: float,
    treatment: str,
    model_version: str = "YOLOv8 v1",
):
    prediction = DiseasePrediction(
        farm_id=farm_id,
        crop_name=crop_name,
        image_path=image_path,
        predicted_disease=predicted_disease,
        confidence=confidence,
        treatment=treatment,
        model_version=model_version,
    )

    db.add(prediction)
    db.commit()
    db.refresh(prediction)

    return prediction


def get_prediction_by_id(
    db: Session,
    prediction_id: int,
):
    return (
        db.query(DiseasePrediction)
        .filter(DiseasePrediction.id == prediction_id)
        .first()
    )


def get_prediction_history_by_farm(
    db: Session,
    farm_id: int,
):
    return (
        db.query(DiseasePrediction)
        .filter(DiseasePrediction.farm_id == farm_id)
        .order_by(DiseasePrediction.created_at.desc())
        .all()
    )


def delete_prediction(
    db: Session,
    prediction_id: int,
):
    prediction = (
        db.query(DiseasePrediction)
        .filter(DiseasePrediction.id == prediction_id)
        .first()
    )

    if prediction:
        db.delete(prediction)
        db.commit()

    return prediction