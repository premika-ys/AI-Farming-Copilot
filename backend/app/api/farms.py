from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.dependencies import get_current_user
from app.database.session import get_db
from app.repositories.farmer_repository import get_farmer_by_user

from app.schemas.farm import (
    FarmCreate,
    FarmUpdate,
    FarmResponse,
)

from app.services.farm_service import (
    create_farm_service,
    get_farms_service,
    get_farm_service,
    update_farm_service,
    delete_farm_service,
)

router = APIRouter(
    prefix="/farms",
    tags=["Farms"],
)


# -----------------------------
# Create Farm
# -----------------------------
@router.post(
    "/",
    response_model=FarmResponse,
)
def create_farm(
    farm: FarmCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    farmer = get_farmer_by_user(
        db,
        current_user.id,
    )

    if farmer is None:
        raise HTTPException(
            status_code=404,
            detail="Farmer profile not found.",
        )

    try:
        return create_farm_service(
            db=db,
            farmer_id=farmer.id,
            farm=farm,
        )

    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e),
        )


# -----------------------------
# Get All Farms
# -----------------------------
@router.get(
    "/",
    response_model=list[FarmResponse],
)
def get_my_farms(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    farmer = get_farmer_by_user(
        db,
        current_user.id,
    )

    if farmer is None:
        raise HTTPException(
            status_code=404,
            detail="Farmer profile not found.",
        )

    return get_farms_service(
        db=db,
        farmer_id=farmer.id,
    )


# -----------------------------
# Get Farm By ID
# -----------------------------
@router.get(
    "/{farm_id}",
    response_model=FarmResponse,
)
def get_farm(
    farm_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    farmer = get_farmer_by_user(
        db,
        current_user.id,
    )

    if farmer is None:
        raise HTTPException(
            status_code=404,
            detail="Farmer profile not found.",
        )

    try:
        return get_farm_service(
            db=db,
            farmer_id=farmer.id,
            farm_id=farm_id,
        )

    except ValueError as e:
        raise HTTPException(
            status_code=404,
            detail=str(e),
        )


# -----------------------------
# Update Farm
# -----------------------------
@router.put(
    "/{farm_id}",
    response_model=FarmResponse,
)
def update_farm(
    farm_id: int,
    farm: FarmUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    farmer = get_farmer_by_user(
        db,
        current_user.id,
    )

    if farmer is None:
        raise HTTPException(
            status_code=404,
            detail="Farmer profile not found.",
        )

    try:
        return update_farm_service(
            db=db,
            farmer_id=farmer.id,
            farm_id=farm_id,
            farm_data=farm,
        )

    except ValueError as e:
        raise HTTPException(
            status_code=404,
            detail=str(e),
        )


# -----------------------------
# Delete Farm
# -----------------------------
@router.delete("/{farm_id}")
def delete_farm(
    farm_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    farmer = get_farmer_by_user(
        db,
        current_user.id,
    )

    if farmer is None:
        raise HTTPException(
            status_code=404,
            detail="Farmer profile not found.",
        )

    try:
        return delete_farm_service(
            db=db,
            farmer_id=farmer.id,
            farm_id=farm_id,
        )

    except ValueError as e:
        raise HTTPException(
            status_code=404,
            detail=str(e),
        )