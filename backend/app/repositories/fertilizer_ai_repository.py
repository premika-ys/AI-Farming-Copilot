from sqlalchemy.orm import Session

from app.models.fertilizer_recommendation import (
    FertilizerRecommendation,
)


def save_fertilizer_recommendation(
    db: Session,
    *,
    farm_id: int,
    crop_name: str,
    nitrogen: float,
    phosphorus: float,
    potassium: float,
    temperature: float,
    humidity: float,
    rainfall: float,
    recommended_fertilizer: str,
    confidence: float,
    model_version: str,
):
    recommendation = FertilizerRecommendation(
        farm_id=farm_id,
        crop_name=crop_name,
        nitrogen=nitrogen,
        phosphorus=phosphorus,
        potassium=potassium,
        temperature=temperature,
        humidity=humidity,
        rainfall=rainfall,
        recommended_fertilizer=recommended_fertilizer,
        confidence=confidence,
        model_version=model_version,
    )

    db.add(recommendation)
    db.commit()
    db.refresh(recommendation)

    return recommendation


def get_fertilizer_history(
    db: Session,
    farm_id: int,
):
    return (
        db.query(FertilizerRecommendation)
        .filter(
            FertilizerRecommendation.farm_id == farm_id
        )
        .order_by(
            FertilizerRecommendation.created_at.desc()
        )
        .all()
    )