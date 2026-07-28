from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict


class FertilizerBase(BaseModel):
    fertilizer_name: str
    nitrogen: float
    phosphorus: float
    potassium: float
    description: Optional[str] = None
    application_method: Optional[str] = None


class FertilizerCreate(FertilizerBase):
    pass


class FertilizerUpdate(BaseModel):
    fertilizer_name: Optional[str] = None
    nitrogen: Optional[float] = None
    phosphorus: Optional[float] = None
    potassium: Optional[float] = None
    description: Optional[str] = None
    application_method: Optional[str] = None


class FertilizerResponse(FertilizerBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)