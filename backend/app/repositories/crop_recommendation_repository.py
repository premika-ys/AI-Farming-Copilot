from sqlalchemy.orm import Session

from app.models.crop_recommendation import CropRecommendation


# -------------------------------------------------
# Get All Crop Knowledge
# -------------------------------------------------

def get_all_crop_recommendations(
    db: Session,
):
    return (
        db.query(CropRecommendation)
        .order_by(CropRecommendation.crop_name)
        .all()
    )


# -------------------------------------------------
# Get Crop By Name
# -------------------------------------------------

def get_crop_by_name(
    db: Session,
    crop_name: str,
):
    return (
        db.query(CropRecommendation)
        .filter(
            CropRecommendation.crop_name == crop_name
        )
        .first()
    )


# -------------------------------------------------
# Get Crop By ID
# -------------------------------------------------

def get_crop_by_id(
    db: Session,
    crop_id: int,
):
    return (
        db.query(CropRecommendation)
        .filter(
            CropRecommendation.id == crop_id
        )
        .first()
    )