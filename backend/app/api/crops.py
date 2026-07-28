from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.dependencies import get_current_user
from app.database.session import get_db

from app.repositories.farmer_repository import get_farmer_by_user
from app.repositories.farm_repository import get_farm_by_id

from app.schemas.crop import (
    CropCreate,
    CropUpdate,
    CropResponse,
)

from app.services.crop_service import (
    create_crop_service,
    get_crops_service,
    get_crop_service,
    update_crop_service,
    delete_crop_service,
)

router = APIRouter(
    prefix="/crops",
    tags=["Crops"],
)


# -----------------------------------
# Create Crop
# -----------------------------------

@router.post("/", response_model=CropResponse)
def create_crop(
    farm_id: int,
    crop: CropCreate,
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

    farm = get_farm_by_id(
        db,
        farm_id,
    )

    if farm is None:
        raise HTTPException(
            status_code=404,
            detail="Farm not found.",
        )

    if farm.farmer_id != farmer.id:
        raise HTTPException(
            status_code=403,
            detail="Access denied.",
        )

    return create_crop_service(
        db,
        farm_id,
        crop,
    )


# -----------------------------------
# Get All Crops
# -----------------------------------

@router.get("/", response_model=list[CropResponse])
def get_crops(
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

    farm = get_farm_by_id(
        db,
        farm_id,
    )

    if farm is None:
        raise HTTPException(
            status_code=404,
            detail="Farm not found.",
        )

    if farm.farmer_id != farmer.id:
        raise HTTPException(
            status_code=403,
            detail="Access denied.",
        )

    return get_crops_service(
        db,
        farm_id,
    )


# -----------------------------------
# Get Crop
# -----------------------------------

@router.get("/{crop_id}", response_model=CropResponse)
def get_crop(
    crop_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    try:
        return get_crop_service(
            db,
            crop_id,
        )

    except ValueError as e:
        raise HTTPException(
            status_code=404,
            detail=str(e),
        )


# -----------------------------------
# Update Crop
# -----------------------------------

@router.put("/{crop_id}", response_model=CropResponse)
def update_crop(
    crop_id: int,
    crop: CropUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    try:
        return update_crop_service(
            db,
            crop_id,
            crop,
        )

    except ValueError as e:
        raise HTTPException(
            status_code=404,
            detail=str(e),
        )


# -----------------------------------
# Delete Crop
# -----------------------------------

@router.delete("/{crop_id}")
def delete_crop(
    crop_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    try:
        return delete_crop_service(
            db,
            crop_id,
        )

    except ValueError as e:
        raise HTTPException(
            status_code=404,
            detail=str(e),
        )