from sqlalchemy.orm import Session

from app.models.crop import Crop
from app.schemas.crop import CropCreate, CropUpdate


def create_crop(
    db: Session,
    farm_id: int,
    crop: CropCreate,
):
    db_crop = Crop(
        farm_id=farm_id,

        crop_name=crop.crop_name,
        crop_variety=crop.crop_variety,
        scientific_name=crop.scientific_name,

        category=crop.category,
        season=crop.season,

        sowing_date=crop.sowing_date,
        transplant_date=crop.transplant_date,
        expected_harvest_date=crop.expected_harvest_date,
        actual_harvest_date=crop.actual_harvest_date,

        cultivated_area=crop.cultivated_area,

        expected_yield=crop.expected_yield,
        actual_yield=crop.actual_yield,
        yield_unit=crop.yield_unit,

        growth_stage=crop.growth_stage,
        crop_status=crop.crop_status,

        irrigation_frequency=crop.irrigation_frequency,

        estimated_cost=crop.estimated_cost,
        estimated_revenue=crop.estimated_revenue,

        disease_risk=crop.disease_risk,
        weather_risk=crop.weather_risk,

        ai_recommendation=crop.ai_recommendation,
    )

    db.add(db_crop)
    db.commit()
    db.refresh(db_crop)

    return db_crop


def get_crops_by_farm(
    db: Session,
    farm_id: int,
):
    return (
        db.query(Crop)
        .filter(Crop.farm_id == farm_id)
        .all()
    )


def get_crop_by_farm_id(
    db: Session,
    farm_id: int,
):
    """
    Returns the latest crop registered for the given farm.
    Used by AI modules like Yield Prediction.
    """
    return (
        db.query(Crop)
        .filter(Crop.farm_id == farm_id)
        .order_by(Crop.created_at.desc())
        .first()
    )


def get_crop_by_id(
    db: Session,
    crop_id: int,
):
    return (
        db.query(Crop)
        .filter(Crop.id == crop_id)
        .first()
    )


def update_crop(
    db: Session,
    crop: Crop,
    crop_data: CropUpdate,
):
    update_data = crop_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(crop, key, value)

    db.commit()
    db.refresh(crop)

    return crop


def delete_crop(
    db: Session,
    crop: Crop,
):
    db.delete(crop)
    db.commit()