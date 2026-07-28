from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.database.session import get_db

from app.schemas.soil import (
    SoilCreate,
    SoilUpdate,
    SoilResponse,
)

from app.services.soil_service import (
    create_soil_service,
    get_soil_service,
    get_farm_soil_history_service,
    update_soil_service,
    delete_soil_service,
)

router = APIRouter(
    prefix="/soil",
    tags=["Soil"],
)


# -------------------------------------------------
# Create Soil Test
# -------------------------------------------------

@router.post(
    "/",
    response_model=SoilResponse,
)
def create_soil(
    soil: SoilCreate,
    db: Session = Depends(get_db),
):
    try:
        return create_soil_service(
            db,
            soil,
        )

    except ValueError as e:
        raise HTTPException(
            status_code=404,
            detail=str(e),
        )


# -------------------------------------------------
# Get Soil Test by ID
# -------------------------------------------------

@router.get(
    "/{soil_id}",
    response_model=SoilResponse,
)
def get_soil(
    soil_id: int,
    db: Session = Depends(get_db),
):
    try:
        return get_soil_service(
            db,
            soil_id,
        )

    except ValueError as e:
        raise HTTPException(
            status_code=404,
            detail=str(e),
        )


# -------------------------------------------------
# Get Soil History by Farm
# -------------------------------------------------

@router.get(
    "/farm/{farm_id}",
    response_model=List[SoilResponse],
)
def get_soil_history(
    farm_id: int,
    db: Session = Depends(get_db),
):
    try:
        return get_farm_soil_history_service(
            db,
            farm_id,
        )

    except ValueError as e:
        raise HTTPException(
            status_code=404,
            detail=str(e),
        )


# -------------------------------------------------
# Update Soil Test
# -------------------------------------------------

@router.put(
    "/{soil_id}",
    response_model=SoilResponse,
)
def update_soil(
    soil_id: int,
    soil: SoilUpdate,
    db: Session = Depends(get_db),
):
    try:
        return update_soil_service(
            db,
            soil_id,
            soil,
        )

    except ValueError as e:
        raise HTTPException(
            status_code=404,
            detail=str(e),
        )


# -------------------------------------------------
# Delete Soil Test
# -------------------------------------------------

@router.delete("/{soil_id}")
def delete_soil(
    soil_id: int,
    db: Session = Depends(get_db),
):
    try:
        return delete_soil_service(
            db,
            soil_id,
        )

    except ValueError as e:
        raise HTTPException(
            status_code=404,
            detail=str(e),
        )