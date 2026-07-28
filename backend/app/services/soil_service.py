from sqlalchemy.orm import Session

from app.repositories.farm_repository import get_farm_by_id

from app.repositories.soil_repository import (
    create_soil_test,
    get_soil_by_id,
    get_soil_by_farm,
    update_soil_test,
    delete_soil_test,
)

from app.schemas.soil import (
    SoilCreate,
    SoilUpdate,
)


# -------------------------------------------------
# Create Soil Test
# -------------------------------------------------

def create_soil_service(
    db: Session,
    soil: SoilCreate,
):
    farm = get_farm_by_id(
        db,
        soil.farm_id,
    )

    if farm is None:
        raise ValueError("Farm not found.")

    return create_soil_test(
        db,
        soil,
    )


# -------------------------------------------------
# Get Soil Test By ID
# -------------------------------------------------

def get_soil_service(
    db: Session,
    soil_id: int,
):
    soil = get_soil_by_id(
        db,
        soil_id,
    )

    if soil is None:
        raise ValueError("Soil test not found.")

    return soil


# -------------------------------------------------
# Get Soil History Of Farm
# -------------------------------------------------

def get_farm_soil_history_service(
    db: Session,
    farm_id: int,
):
    farm = get_farm_by_id(
        db,
        farm_id,
    )

    if farm is None:
        raise ValueError("Farm not found.")

    return get_soil_by_farm(
        db,
        farm_id,
    )


# -------------------------------------------------
# Update Soil Test
# -------------------------------------------------

def update_soil_service(
    db: Session,
    soil_id: int,
    soil: SoilUpdate,
):
    db_soil = get_soil_by_id(
        db,
        soil_id,
    )

    if db_soil is None:
        raise ValueError("Soil test not found.")

    return update_soil_test(
        db,
        db_soil,
        soil,
    )


# -------------------------------------------------
# Delete Soil Test
# -------------------------------------------------

def delete_soil_service(
    db: Session,
    soil_id: int,
):
    db_soil = get_soil_by_id(
        db,
        soil_id,
    )

    if db_soil is None:
        raise ValueError("Soil test not found.")

    delete_soil_test(
        db,
        db_soil,
    )

    return {
        "message": "Soil test deleted successfully."
    }