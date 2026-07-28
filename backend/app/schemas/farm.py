from datetime import datetime

from pydantic import BaseModel, Field

from app.core.constants import DEFAULT_COUNTRY
from app.core.enums import (
    AreaUnit,
    IrrigationType,
    OwnershipType,
    SoilType,
    WaterSource,
)


class FarmCreate(BaseModel):
    # Basic Information
    farm_name: str = Field(..., min_length=3, max_length=100)
    farm_code: str = Field(..., min_length=3, max_length=50)

    # Ownership
    ownership_type: OwnershipType

    # Land
    area: float = Field(..., gt=0)
    area_unit: AreaUnit

    # Location
    village: str
    taluk: str | None = None
    district: str
    state: str
    country: str = DEFAULT_COUNTRY
    postal_code: str | None = None

    # GPS
    latitude: float | None = None
    longitude: float |None = None
    elevation: float | None = None

    # Soil
    soil_type: SoilType | None = None

    # Water
    irrigation_type: IrrigationType | None = None
    water_source: WaterSource | None = None


class FarmUpdate(BaseModel):
    farm_name: str | None = None
    farm_code: str | None = None

    ownership_type: OwnershipType | None = None

    area: float | None = None
    area_unit: AreaUnit | None = None

    village: str | None = None
    taluk: str | None = None
    district: str | None = None
    state: str | None = None
    country: str | None = None
    postal_code: str | None = None

    latitude: float | None = None
    longitude: float | None = None
    elevation: float | None = None

    soil_type: SoilType | None = None

    irrigation_type: IrrigationType | None = None
    water_source: WaterSource | None = None

    is_active: bool | None = None


class FarmResponse(BaseModel):
    id: int
    farmer_id: int

    farm_name: str
    farm_code: str

    ownership_type: OwnershipType

    area: float
    area_unit: AreaUnit

    village: str
    taluk: str | None
    district: str
    state: str
    country: str
    postal_code: str | None

    latitude: float | None
    longitude: float | None
    elevation: float | None

    soil_type: SoilType | None

    irrigation_type: IrrigationType | None
    water_source: WaterSource | None

    is_active: bool

    created_at: datetime
    updated_at: datetime

    model_config = {
        "from_attributes": True
    }