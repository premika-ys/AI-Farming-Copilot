# from random import uniform


# def predict_yield(
#     crop_name: str,
#     soil,
#     weather,
# ):
#     """
#     Temporary prediction.

#     Will be replaced with
#     Random Forest model.
#     """

#     predicted = round(
#         uniform(2.5, 6.5),
#         2,
#     )

#     confidence = round(
#         uniform(88, 97),
#         2,
#     )

#     return {
#         "crop": crop_name,
#         "predicted_yield": predicted,
#         "confidence": confidence,
#     }

from datetime import datetime

from sqlalchemy.orm import Session

from app.ml.inference.predict_yield import predict_yield

from app.repositories.farm_repository import get_farm_by_id
from app.repositories.crop_repository import get_crop_by_farm_id
from app.repositories.yield_prediction_repository import (
    create_yield_prediction,
)


async def predict_crop_yield(
    db: Session,
    farm_id: int,
):
    # -------------------------
    # Get Farm
    # -------------------------

    farm = get_farm_by_id(
        db=db,
        farm_id=farm_id,
    )

    if farm is None:
        raise Exception("Farm not found")

    # -------------------------
    # Get Latest Crop
    # -------------------------

    crop = get_crop_by_farm_id(
        db=db,
        farm_id=farm_id,
    )

    if crop is None:
        raise Exception("No crop found for this farm")

    # -------------------------
    # Predict Yield
    # -------------------------

    predicted_yield = predict_yield(
        crop=crop.crop_name,
        year=datetime.now().year,
        season=crop.season.value,
        state=farm.state,
        area=crop.cultivated_area or 0,
        production=crop.actual_yield or crop.expected_yield or 0,
        fertilizer=0,
        pesticide=0,
    )

    # -------------------------
    # Save Prediction
    # -------------------------

    create_yield_prediction(
        db=db,
        farm_id=farm.id,
        crop_name=crop.crop_name,
        predicted_yield=predicted_yield,
    )

    # -------------------------
    # Response
    # -------------------------

    return {
        "farm_id": farm.id,
        "farm_name": farm.farm_name,
        "crop": crop.crop_name,
        "predicted_yield": predicted_yield,
        "unit": "tons/hectare",
        "model": "Random Forest Regressor v1",
    }