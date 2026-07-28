from sqlalchemy.orm import Session

from app.models.soil import Soil
from app.schemas.soil import SoilCreate, SoilUpdate


# -----------------------------------------
# Create Soil Test
# -----------------------------------------

def create_soil_test(
    db: Session,
    soil: SoilCreate,
):
    db_soil = Soil(
        **soil.model_dump()
    )

    db.add(db_soil)
    db.commit()
    db.refresh(db_soil)

    return db_soil


# -----------------------------------------
# Get Soil Test by ID
# -----------------------------------------

def get_soil_by_id(
    db: Session,
    soil_id: int,
):
    return (
        db.query(Soil)
        .filter(Soil.id == soil_id)
        .first()
    )


# -----------------------------------------
# Get All Soil Tests for a Farm
# -----------------------------------------

def get_soil_by_farm(
    db: Session,
    farm_id: int,
):
    return (
        db.query(Soil)
        .filter(Soil.farm_id == farm_id)
        .order_by(Soil.test_date.desc())
        .all()
    )


# -----------------------------------------
# Update Soil Test
# -----------------------------------------

def update_soil_test(
    db: Session,
    db_soil: Soil,
    soil: SoilUpdate,
):
    update_data = soil.model_dump(
        exclude_unset=True
    )

    for key, value in update_data.items():
        setattr(
            db_soil,
            key,
            value,
        )

    db.commit()
    db.refresh(db_soil)

    return db_soil


# -----------------------------------------
# Delete Soil Test
# -----------------------------------------

def delete_soil_test(
    db: Session,
    db_soil: Soil,
):
    db.delete(db_soil)
    db.commit()


def get_latest_soil_test(
    db: Session,
    farm_id: int,
):
    return (
        db.query(Soil)
        .filter(Soil.farm_id == farm_id)
        .order_by(Soil.test_date.desc())
        .first()
    )