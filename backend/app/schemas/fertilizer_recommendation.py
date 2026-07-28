from datetime import datetime

from pydantic import BaseModel


class FertilizerRecommendationResponse(BaseModel):
    id: int
    farm_id: int
    crop_name: str

    nitrogen: float
    phosphorus: float
    potassium: float

    temperature: float
    humidity: float
    rainfall: float

    recommended_fertilizer: str

    confidence: float
    model_version: str

    created_at: datetime

    model_config = {
        "from_attributes": True
    }