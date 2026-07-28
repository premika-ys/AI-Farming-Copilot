from sqlalchemy.orm import Session

from app.models.farmer import Farmer
from app.schemas.farmer import FarmerCreate, FarmerUpdate


def create_farmer(
    db: Session,
    user_id: int,
    farmer: FarmerCreate,
):
    db_farmer = Farmer(
        user_id=user_id,

        # Personal Information
        full_name=farmer.full_name,
        phone=farmer.phone,
        email=farmer.email,

        age=farmer.age,
        gender=farmer.gender,
        date_of_birth=farmer.date_of_birth,

        # Professional Information
        education=farmer.education,
        occupation=farmer.occupation,
        experience_years=farmer.experience_years,

        # Financial
        annual_income=farmer.annual_income,

        # Preferences
        preferred_language=farmer.preferred_language,
    )

    db.add(db_farmer)
    db.commit()
    db.refresh(db_farmer)

    return db_farmer


def get_farmer_by_user(
    db: Session,
    user_id: int,
):
    return (
        db.query(Farmer)
        .filter(Farmer.user_id == user_id)
        .first()
    )


def get_farmer_by_id(
    db: Session,
    farmer_id: int,
):
    return (
        db.query(Farmer)
        .filter(Farmer.id == farmer_id)
        .first()
    )


def update_farmer(
    db: Session,
    farmer: Farmer,
    farmer_data: FarmerUpdate,
):
    update_data = farmer_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(farmer, key, value)

    db.commit()
    db.refresh(farmer)

    return farmer


def delete_farmer(
    db: Session,
    farmer: Farmer,
):
    db.delete(farmer)
    db.commit()