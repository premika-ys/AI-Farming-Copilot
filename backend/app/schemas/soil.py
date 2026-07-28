from datetime import date
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


# -----------------------------------------
# Create Soil Test
# -----------------------------------------

class SoilCreate(BaseModel):
    farm_id: int

    test_date: date

    ph: float = Field(..., ge=0, le=14)

    nitrogen: float = Field(..., ge=0)

    phosphorus: float = Field(..., ge=0)

    potassium: float = Field(..., ge=0)

    organic_carbon: Optional[float] = Field(None, ge=0)

    moisture: Optional[float] = Field(None, ge=0)

    electrical_conductivity: Optional[float] = Field(None, ge=0)

    notes: Optional[str] = None


# -----------------------------------------
# Update Soil Test
# -----------------------------------------

class SoilUpdate(BaseModel):
    test_date: Optional[date] = None

    ph: Optional[float] = Field(None, ge=0, le=14)

    nitrogen: Optional[float] = Field(None, ge=0)

    phosphorus: Optional[float] = Field(None, ge=0)

    potassium: Optional[float] = Field(None, ge=0)

    organic_carbon: Optional[float] = Field(None, ge=0)

    moisture: Optional[float] = Field(None, ge=0)

    electrical_conductivity: Optional[float] = Field(None, ge=0)

    notes: Optional[str] = None


# -----------------------------------------
# Response Schema
# -----------------------------------------

class SoilResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int

    farm_id: int

    test_date: date

    ph: float

    nitrogen: float

    phosphorus: float

    potassium: float

    organic_carbon: Optional[float]

    moisture: Optional[float]

    electrical_conductivity: Optional[float]

    notes: Optional[str]