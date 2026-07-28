from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.services.weather_service import (
    get_weather_service,
    get_weather_by_farm,
    get_forecast_by_farm,
)

router = APIRouter(
    prefix="/weather",
    tags=["Weather"],
)


# -------------------------------------------------
# Manual Weather (Testing)
# -------------------------------------------------

@router.get("/current")
async def current_weather(
    latitude: float,
    longitude: float,
):
    return await get_weather_service(
        latitude,
        longitude,
    )


# -------------------------------------------------
# Automatic Farm Weather (Production)
# -------------------------------------------------

@router.get("/farm/{farm_id}")
async def farm_weather(
    farm_id: int,
    db: Session = Depends(get_db),
):
    try:
        return await get_weather_by_farm(
            db,
            farm_id,
        )

    except ValueError as e:
        raise HTTPException(
            status_code=404,
            detail=str(e),
        )


# -------------------------------------------------
# 7-Day Weather Forecast
# -------------------------------------------------

@router.get("/farm/{farm_id}/forecast")
async def farm_forecast(
    farm_id: int,
    db: Session = Depends(get_db),
):
    try:
        return await get_forecast_by_farm(
            db,
            farm_id,
        )

    except ValueError as e:
        raise HTTPException(
            status_code=404,
            detail=str(e),
        )