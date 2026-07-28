from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.core.dependencies import get_current_user

from app.schemas.farmer import (
    FarmerCreate,
    FarmerUpdate,
    FarmerResponse,
)

from app.services.farmer_service import (
    create_farmer_service,
    get_farmer_service,
    update_farmer_service,
    delete_farmer_service,
)

router = APIRouter(
    prefix="/farmers",
    tags=["Farmers"],
)


@router.post(
    "/",
    response_model=FarmerResponse,
)
def create_farmer(
    farmer: FarmerCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    try:
        return create_farmer_service(
            db,
            current_user.id,
            farmer,
        )
    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e),
        )


@router.get(
    "/me",
    response_model=FarmerResponse,
)
def get_my_farmer(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    try:
        return get_farmer_service(
            db,
            current_user.id,
        )
    except ValueError as e:
        raise HTTPException(
            status_code=404,
            detail=str(e),
        )


@router.put(
    "/me",
    response_model=FarmerResponse,
)
def update_my_farmer(
    farmer: FarmerUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    try:
        return update_farmer_service(
            db,
            current_user.id,
            farmer,
        )
    except ValueError as e:
        raise HTTPException(
            status_code=404,
            detail=str(e),
        )


@router.delete("/me")
def delete_my_farmer(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    try:
        return delete_farmer_service(
            db,
            current_user.id,
        )
    except ValueError as e:
        raise HTTPException(
            status_code=404,
            detail=str(e),
        )