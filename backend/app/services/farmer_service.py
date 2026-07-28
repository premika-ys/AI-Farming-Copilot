from sqlalchemy.orm import Session

from app.repositories.farmer_repository import (
    create_farmer,
    delete_farmer,
    get_farmer_by_id,
    get_farmer_by_user,
    update_farmer,
)
from app.schemas.farmer import FarmerCreate, FarmerUpdate


def create_farmer_service(
    db: Session,
    user_id: int,
    farmer: FarmerCreate,
):
    existing_farmer = get_farmer_by_user(db, user_id)

    if existing_farmer:
        raise ValueError("Farmer profile already exists.")

    return create_farmer(
        db=db,
        user_id=user_id,
        farmer=farmer,
    )


def get_farmer_service(
    db: Session,
    user_id: int,
):
    farmer = get_farmer_by_user(db, user_id)

    if not farmer:
        raise ValueError("Farmer profile not found.")

    return farmer


def update_farmer_service(
    db: Session,
    user_id: int,
    farmer_data: FarmerUpdate,
):
    farmer = get_farmer_by_user(db, user_id)

    if not farmer:
        raise ValueError("Farmer profile not found.")

    return update_farmer(
        db=db,
        farmer=farmer,
        farmer_data=farmer_data,
    )


def delete_farmer_service(
    db: Session,
    user_id: int,
):
    farmer = get_farmer_by_user(db, user_id)

    if not farmer:
        raise ValueError("Farmer profile not found.")

    delete_farmer(
        db=db,
        farmer=farmer,
    )

    return {
        "message": "Farmer profile deleted successfully."
    }


def get_farmer_by_id_service(
    db: Session,
    farmer_id: int,
):
    farmer = get_farmer_by_id(db, farmer_id)

    if not farmer:
        raise ValueError("Farmer not found.")

    return farmer