import os
import shutil
from uuid import uuid4

from fastapi import HTTPException, UploadFile
from sqlalchemy.orm import Session

from app.ml.disease.disease_detector import detect_disease
from app.models.crop import Crop
from app.models.farm import Farm
from app.repositories.disease_prediction_repository import (
    save_disease_prediction,
)

UPLOAD_FOLDER = "app/ml/disease/uploads"


def predict_disease_for_farm(
    db: Session,
    farm_id: int,
    image: UploadFile,
):
    """
    Upload leaf image, predict disease using YOLOv8,
    store prediction in database and return response.
    """

    # ---------------------------------------------------------
    # Check Farm
    # ---------------------------------------------------------

    farm = (
        db.query(Farm)
        .filter(Farm.id == farm_id)
        .first()
    )

    if not farm:
        raise HTTPException(
            status_code=404,
            detail="Farm not found",
        )

    # ---------------------------------------------------------
    # Get Crop
    # ---------------------------------------------------------

    crop = (
        db.query(Crop)
        .filter(Crop.farm_id == farm_id)
        .first()
    )

    if not crop:
        raise HTTPException(
            status_code=404,
            detail="Crop not found for this farm",
        )

    # ---------------------------------------------------------
    # Save Uploaded Image
    # ---------------------------------------------------------

    os.makedirs(UPLOAD_FOLDER, exist_ok=True)

    extension = image.filename.split(".")[-1]

    filename = f"{uuid4()}.{extension}"

    image_path = os.path.join(
        UPLOAD_FOLDER,
        filename,
    )

    with open(image_path, "wb") as buffer:
        shutil.copyfileobj(
            image.file,
            buffer,
        )

    # ---------------------------------------------------------
    # YOLOv8 Prediction
    # ---------------------------------------------------------

    try:
        result = detect_disease(image_path)

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Disease prediction failed: {str(e)}",
        )

    # ---------------------------------------------------------
    # Save Prediction
    # ---------------------------------------------------------

    prediction = save_disease_prediction(
        db=db,
        farm_id=farm.id,
        crop_name=crop.crop_name,
        image_path=image_path,
        predicted_disease=result["predicted_disease"],
        confidence=result["confidence"],
        treatment=result["treatment"],
        model_version=result["model_version"],
    )

    # ---------------------------------------------------------
    # API Response
    # ---------------------------------------------------------

    return {
        "farm_id": prediction.farm_id,
        "farm_name": farm.farm_name,
        "crop": prediction.crop_name,
        "predicted_disease": prediction.predicted_disease,
        "confidence": round(prediction.confidence * 100, 2),
        "confidence_unit": "%",
        "treatment": prediction.treatment,
        "image_url": prediction.image_path,
        "model_version": prediction.model_version,
        "created_at": prediction.created_at,
    }