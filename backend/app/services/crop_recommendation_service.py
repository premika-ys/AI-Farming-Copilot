from sqlalchemy.orm import Session

from app.repositories.farm_repository import get_farm_coordinates
from app.repositories.soil_repository import get_latest_soil_test
from app.repositories.crop_recommendation_repository import (
    get_all_crop_recommendations,
)

from app.integrations.weather.client import get_current_weather

from app.services.crop_ai import calculate_crop_score


# -------------------------------------------------
# AI Crop Recommendation Service
# -------------------------------------------------

async def recommend_crop_for_farm(
    db: Session,
    farm_id: int,
):
    # -----------------------------------------
    # Get Farm
    # -----------------------------------------

    farm = get_farm_coordinates(
        db,
        farm_id,
    )

    if farm is None:
        raise ValueError("Farm not found.")

    if farm["latitude"] is None or farm["longitude"] is None:
        raise ValueError("Farm does not have GPS coordinates.")

    # -----------------------------------------
    # Get Latest Soil Test
    # -----------------------------------------

    soil = get_latest_soil_test(
        db,
        farm_id,
    )

    if soil is None:
        raise ValueError("No soil test found.")

    # -----------------------------------------
    # Get Current Weather
    # -----------------------------------------

    weather_data = await get_current_weather(
        farm["latitude"],
        farm["longitude"],
    )

    weather = {
        "temperature": weather_data["current"]["temperature_2m"],
    }

    # -----------------------------------------
    # Get Crop Knowledge Base
    # -----------------------------------------

    crops = get_all_crop_recommendations(db)

    recommendations = []

    for crop in crops:

        score, reasons = calculate_crop_score(
            crop,
            soil,
            weather,
        )

        recommendations.append(
            {
                "crop": crop.crop_name,
                "score": score,
                "confidence": score,
                "expected_yield": crop.expected_yield,
                "growing_days": crop.growing_days,
                "reasons": reasons,
            }
        )

    # -----------------------------------------
    # Sort by Highest Score
    # -----------------------------------------

    recommendations.sort(
        key=lambda x: x["score"],
        reverse=True,
    )

    return recommendations[:3]