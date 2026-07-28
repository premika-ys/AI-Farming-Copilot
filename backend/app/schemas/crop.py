from datetime import date, datetime

from pydantic import BaseModel, Field

from app.core.enums import (
    CropCategory,
    CropSeason,
    CropStatus,
    GrowthStage,
    IrrigationFrequency,
    YieldUnit,
)


class CropCreate(BaseModel):
    # Basic Information
    crop_name: str = Field(..., min_length=2, max_length=100)
    crop_variety: str | None = None
    scientific_name: str | None = None

    category: CropCategory
    season: CropSeason

    # Cultivation
    sowing_date: date | None = None
    transplant_date: date | None = None
    expected_harvest_date: date | None = None
    actual_harvest_date: date | None = None

    # Area
    cultivated_area: float | None = Field(default=None, gt=0)

    # Production
    expected_yield: float | None = Field(default=None, ge=0)
    actual_yield: float | None = Field(default=None, ge=0)

    yield_unit: YieldUnit | None = None

    # Status
    growth_stage: GrowthStage | None = None
    crop_status: CropStatus = CropStatus.PLANNED

    irrigation_frequency: IrrigationFrequency | None = None

    # Financial
    estimated_cost: float | None = Field(default=None, ge=0)
    estimated_revenue: float | None = Field(default=None, ge=0)

    # AI
    disease_risk: float | None = Field(default=None, ge=0, le=100)
    weather_risk: float | None = Field(default=None, ge=0, le=100)

    ai_recommendation: str | None = None


class CropUpdate(BaseModel):
    crop_name: str | None = None
    crop_variety: str | None = None
    scientific_name: str | None = None

    category: CropCategory | None = None
    season: CropSeason | None = None

    sowing_date: date | None = None
    transplant_date: date | None = None
    expected_harvest_date: date | None = None
    actual_harvest_date: date | None = None

    cultivated_area: float | None = None

    expected_yield: float | None = None
    actual_yield: float | None = None

    yield_unit: YieldUnit | None = None

    growth_stage: GrowthStage | None = None
    crop_status: CropStatus | None = None

    irrigation_frequency: IrrigationFrequency | None = None

    estimated_cost: float | None = None
    estimated_revenue: float | None = None

    disease_risk: float | None = None
    weather_risk: float | None = None

    ai_recommendation: str | None = None

    is_active: bool | None = None


class CropResponse(BaseModel):
    id: int
    farm_id: int

    crop_name: str
    crop_variety: str | None
    scientific_name: str | None

    category: CropCategory
    season: CropSeason

    sowing_date: date | None
    transplant_date: date | None
    expected_harvest_date: date | None
    actual_harvest_date: date | None

    cultivated_area: float | None

    expected_yield: float | None
    actual_yield: float | None

    yield_unit: YieldUnit | None

    growth_stage: GrowthStage | None
    crop_status: CropStatus

    irrigation_frequency: IrrigationFrequency | None

    estimated_cost: float | None
    estimated_revenue: float | None

    disease_risk: float | None
    weather_risk: float | None

    ai_recommendation: str | None

    is_active: bool

    created_at: datetime
    updated_at: datetime

    model_config = {
        "from_attributes": True
    }