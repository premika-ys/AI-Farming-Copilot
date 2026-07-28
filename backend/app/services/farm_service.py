from sqlalchemy.orm import Session

from app.repositories.farm_repository import (
    create_farm,
    delete_farm,
    get_farm_by_id,
    get_farms_by_farmer,
    update_farm,
)
from app.schemas.farm import FarmCreate, FarmUpdate


def create_farm_service(
    db: Session,
    farmer_id: int,
    farm: FarmCreate,
):
    farms = get_farms_by_farmer(db, farmer_id)

    for existing_farm in farms:
        if existing_farm.farm_code == farm.farm_code:
            raise ValueError("Farm code already exists.")

    return create_farm(
        db=db,
        farmer_id=farmer_id,
        farm=farm,
    )


def get_farms_service(
    db: Session,
    farmer_id: int,
):
    return get_farms_by_farmer(db, farmer_id)


def get_farm_service(
    db: Session,
    farmer_id: int,
    farm_id: int,
):
    farm = get_farm_by_id(db, farm_id)

    if not farm:
        raise ValueError("Farm not found.")

    if farm.farmer_id != farmer_id:
        raise ValueError("Access denied.")

    return farm


def update_farm_service(
    db: Session,
    farmer_id: int,
    farm_id: int,
    farm_data: FarmUpdate,
):
    farm = get_farm_by_id(db, farm_id)

    if not farm:
        raise ValueError("Farm not found.")

    if farm.farmer_id != farmer_id:
        raise ValueError("Access denied.")

    return update_farm(
        db=db,
        farm=farm,
        farm_data=farm_data,
    )


def delete_farm_service(
    db: Session,
    farmer_id: int,
    farm_id: int,
):
    farm = get_farm_by_id(db, farm_id)

    if not farm:
        raise ValueError("Farm not found.")

    if farm.farmer_id != farmer_id:
        raise ValueError("Access denied.")

    delete_farm(
        db=db,
        farm=farm,
    )

    return {
        "message": "Farm deleted successfully."
    }