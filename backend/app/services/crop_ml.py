from sqlalchemy.orm import Session

from app.ml.inference.predict_crop import predict_crop
from app.repositories.farm_repository import get_farm_by_id
from app.repositories.soil_repository import get_latest_soil_test
from app.services.weather_service import get_weather_by_farm


async def recommend_crop_ml(
    db: Session,
    farm_id: int,
):
    """
    Generate crop recommendation using the trained ML model.
    """

    # Get Farm
    farm = get_farm_by_id(
        db,
        farm_id,
    )

    if farm is None:
        raise ValueError("Farm not found.")

    # Get Latest Soil Test
    soil = get_latest_soil_test(
        db,
        farm_id,
    )

    if soil is None:
        raise ValueError("No soil test found for this farm.")

    # Get Weather
    weather = await get_weather_by_farm(
        db,
        farm_id,
    )

    # Predict Crop
    prediction = predict_crop(
        nitrogen=soil.nitrogen,
        phosphorus=soil.phosphorus,
        potassium=soil.potassium,
        temperature=weather["temperature"],
        humidity=weather["humidity"],
        ph=soil.ph,
        rainfall=weather["precipitation"],
    )

    return {
        "farm_id": farm.id,
        "farm_name": farm.farm_name,
        "recommended_crop": prediction["recommended_crop"],
        "confidence": "ML Model (Random Forest)",

        "soil": {
            "nitrogen": soil.nitrogen,
            "phosphorus": soil.phosphorus,
            "potassium": soil.potassium,
            "ph": soil.ph,
        },

        "weather": {
            "temperature": weather["temperature"],
            "humidity": weather["humidity"],
            "rainfall": weather["precipitation"],
        },
    }