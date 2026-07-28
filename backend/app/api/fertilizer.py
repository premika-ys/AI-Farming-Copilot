from sqlalchemy.orm import Session

from fastapi import APIRouter, Depends, HTTPException, status

from app.database.session import get_db

from app.schemas.fertilizer import (
    FertilizerCreate,
    FertilizerResponse,
    FertilizerUpdate,
)

from app.repositories.fertilizer_repository import (
    create_fertilizer,
    delete_fertilizer,
    get_all_fertilizers,
    get_fertilizer_by_id,
    get_fertilizer_by_name,
    update_fertilizer,
)

from app.services.fertilizer_service import (
    get_fertilizer_recommendation,
)

router = APIRouter(
    prefix="/fertilizers",
    tags=["Fertilizers"],
)


# -------------------------------------------------
# Create Fertilizer
# -------------------------------------------------

@router.post(
    "/",
    response_model=FertilizerResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_new_fertilizer(
    fertilizer: FertilizerCreate,
    db: Session = Depends(get_db),
):
    existing = get_fertilizer_by_name(
        db,
        fertilizer.fertilizer_name,
    )

    if existing:
        raise HTTPException(
            status_code=400,
            detail="Fertilizer already exists.",
        )

    return create_fertilizer(
        db,
        fertilizer,
    )


# -------------------------------------------------
# Get All Fertilizers
# -------------------------------------------------

@router.get(
    "/",
    response_model=list[FertilizerResponse],
)
def read_all_fertilizers(
    db: Session = Depends(get_db),
):
    return get_all_fertilizers(db)


# -------------------------------------------------
# Get Fertilizer By ID
# -------------------------------------------------

@router.get(
    "/{fertilizer_id}",
    response_model=FertilizerResponse,
)
def read_fertilizer(
    fertilizer_id: int,
    db: Session = Depends(get_db),
):
    fertilizer = get_fertilizer_by_id(
        db,
        fertilizer_id,
    )

    if fertilizer is None:
        raise HTTPException(
            status_code=404,
            detail="Fertilizer not found.",
        )

    return fertilizer


# -------------------------------------------------
# Update Fertilizer
# -------------------------------------------------

@router.put(
    "/{fertilizer_id}",
    response_model=FertilizerResponse,
)
def edit_fertilizer(
    fertilizer_id: int,
    fertilizer: FertilizerUpdate,
    db: Session = Depends(get_db),
):
    db_fertilizer = get_fertilizer_by_id(
        db,
        fertilizer_id,
    )

    if db_fertilizer is None:
        raise HTTPException(
            status_code=404,
            detail="Fertilizer not found.",
        )

    return update_fertilizer(
        db,
        db_fertilizer,
        fertilizer,
    )


# -------------------------------------------------
# Delete Fertilizer
# -------------------------------------------------

@router.delete(
    "/{fertilizer_id}",
)
def remove_fertilizer(
    fertilizer_id: int,
    db: Session = Depends(get_db),
):
    fertilizer = get_fertilizer_by_id(
        db,
        fertilizer_id,
    )

    if fertilizer is None:
        raise HTTPException(
            status_code=404,
            detail="Fertilizer not found.",
        )

    delete_fertilizer(
        db,
        fertilizer,
    )

    return {
        "message": "Fertilizer deleted successfully."
    }


# -------------------------------------------------
# AI Fertilizer Recommendation
# -------------------------------------------------

@router.get(
    "/recommendation/farm/{farm_id}",
)
async def fertilizer_recommendation(
    farm_id: int,
    db: Session = Depends(get_db),
):
    try:
        return await get_fertilizer_recommendation(
            db,
            farm_id,
        )

    except ValueError as e:
        raise HTTPException(
            status_code=404,
            detail=str(e),
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e),
        )