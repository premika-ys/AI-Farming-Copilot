from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.session import get_db    
from app.services.fertilizer_ml import recommend_fertilizer_ml

router = APIRouter(
    prefix="/fertilizer-recommendation",
    tags=["AI - Fertilizer Recommendation"],
)


@router.get("/farm/{farm_id}")
async def get_fertilizer_recommendation(
    farm_id: int,
    db: Session = Depends(get_db),
):
    try:
        return await recommend_fertilizer_ml(
            db=db,
            farm_id=farm_id,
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