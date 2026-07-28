from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict


class YieldPredictionBase(BaseModel):
    crop_name: str
    predicted_yield: float
    confidence: float
    model_version: Optional[str] = "v1.0"


class YieldPredictionCreate(YieldPredictionBase):
    farm_id: int


class YieldPredictionUpdate(BaseModel):
    crop_name: Optional[str] = None
    predicted_yield: Optional[float] = None
    confidence: Optional[float] = None
    model_version: Optional[str] = None


class YieldPredictionResponse(YieldPredictionBase):
    id: int
    farm_id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)