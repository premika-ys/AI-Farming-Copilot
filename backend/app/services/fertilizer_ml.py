from sqlalchemy.orm import Session

from app.ml.inference.predict_fertilizer import predict_fertilizer

from app.repositories.crop_repository import get_crop_by_farm_id
from app.repositories.farm_repository import get_farm_by_id
from app.repositories.soil_repository import get_latest_soil_test
from app.repositories.fertilizer_ai_repository import (
    save_fertilizer_recommendation,
)

from app.services.weather_service import get_weather_by_farm


async def recommend_fertilizer_ml(
    db: Session,
    farm_id: int,
):
    """
    Generate fertilizer recommendation using the trained
    Random Forest model.
    """

    # -------------------------
    # Get Farm
    # -------------------------

    farm = get_farm_by_id(
        db,
        farm_id,
    )

    if farm is None:
        raise ValueError("Farm not found.")

    # -------------------------
    # Get Latest Soil Test
    # -------------------------

    soil = get_latest_soil_test(
        db,
        farm_id,
    )

    if soil is None:
        raise ValueError("No soil test found for this farm.")

    # -------------------------
    # Get Latest Crop
    # -------------------------

    crop = get_crop_by_farm_id(
        db,
        farm_id,
    )

    if crop is None:
        raise ValueError("No crop found for this farm.")

    # -------------------------
    # Get Weather
    # -------------------------

    weather = await get_weather_by_farm(
        db,
        farm_id,
    )

    # -------------------------
    # Validate Required Data
    # -------------------------

    if farm.soil_type is None:
        raise ValueError("Farm soil type is missing.")

    if crop.season is None:
        raise ValueError("Crop season is missing.")

    if crop.growth_stage is None:
        raise ValueError("Crop growth stage is missing.")

    # -------------------------
    # ML Prediction
    # -------------------------

    recommended_fertilizer = predict_fertilizer(
        soil_type=farm.soil_type.value,
        soil_ph=soil.ph,
        soil_moisture=soil.moisture,
        organic_carbon=soil.organic_carbon,
        electrical_conductivity=soil.electrical_conductivity,
        nitrogen=soil.nitrogen,
        phosphorus=soil.phosphorus,
        potassium=soil.potassium,
        temperature=weather["temperature"],
        humidity=weather["humidity"],
        rainfall=weather["precipitation"],
        crop_type=crop.crop_name,
        crop_growth_stage=crop.growth_stage.value,
        season=crop.season.value,
    )

    # -------------------------
    # Save Recommendation
    # -------------------------

    recommendation = save_fertilizer_recommendation(
        db=db,
        farm_id=farm.id,
        crop_name=crop.crop_name,
        nitrogen=soil.nitrogen,
        phosphorus=soil.phosphorus,
        potassium=soil.potassium,
        temperature=weather["temperature"],
        humidity=weather["humidity"],
        rainfall=weather["precipitation"],
        recommended_fertilizer=recommended_fertilizer,
        confidence=0.874,
        model_version="Random Forest v1",
    )

    # -------------------------
    # Response
    # -------------------------

    return {
        "farm_id": recommendation.farm_id,
        "farm_name": farm.farm_name,

        "crop": recommendation.crop_name,

        "recommended_fertilizer": recommendation.recommended_fertilizer,

        "confidence": recommendation.confidence,

        "model_version": recommendation.model_version,

        "soil": {
            "soil_type": farm.soil_type.value,
            "ph": soil.ph,
            "moisture": soil.moisture,
            "organic_carbon": soil.organic_carbon,
            "electrical_conductivity": soil.electrical_conductivity,
            "nitrogen": soil.nitrogen,
            "phosphorus": soil.phosphorus,
            "potassium": soil.potassium,
        },

        "weather": {
            "temperature": weather["temperature"],
            "humidity": weather["humidity"],
            "rainfall": weather["precipitation"],
        },

        "created_at": recommendation.created_at,
    }