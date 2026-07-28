from datetime import datetime
from pydantic import BaseModel, ConfigDict


class DiseasePredictionResponse(BaseModel):
    farm_id: int
    farm_name: str
    crop: str

    predicted_disease: str
    confidence: float
    treatment: str

    image_url: str

    model_version: str

    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class DiseasePredictionHistory(BaseModel):
    id: int

    crop_name: str

    predicted_disease: str

    confidence: float

    treatment: str

    image_url: str

    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class DiseasePredictionDetail(BaseModel):
    id: int

    farm_id: int

    crop_name: str

    predicted_disease: str

    confidence: float

    treatment: str

    image_path: str

    model_version: str

    created_at: datetime

    model_config = ConfigDict(from_attributes=True)