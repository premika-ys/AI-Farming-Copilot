from datetime import datetime

from sqlalchemy import (
    Boolean,
    Column,
    Date,
    DateTime,
    Enum,
    Float,
    ForeignKey,
    Integer,
    String,
    Text,
)

from sqlalchemy.orm import relationship

from app.database.database import Base

from app.core.enums import (
    CropCategory,
    CropSeason,
    CropStatus,
    GrowthStage,
    IrrigationFrequency,
    YieldUnit,
)


class Crop(Base):
    __tablename__ = "crops"

    id = Column(Integer, primary_key=True, index=True)

    farm_id = Column(
        Integer,
        ForeignKey("farms.id"),
        nullable=False,
    )

    # -------------------------
    # Basic Information
    # -------------------------

    crop_name = Column(
        String(100),
        nullable=False,
    )

    crop_variety = Column(
        String(100),
    )

    scientific_name = Column(
        String(150),
    )

    category = Column(
        Enum(CropCategory),
        nullable=False,
    )

    season = Column(
        Enum(CropSeason),
        nullable=False,
    )

    # -------------------------
    # Cultivation
    # -------------------------

    sowing_date = Column(Date)

    transplant_date = Column(Date)

    expected_harvest_date = Column(Date)

    actual_harvest_date = Column(Date)

    # -------------------------
    # Area
    # -------------------------

    cultivated_area = Column(Float)

    # -------------------------
    # Production
    # -------------------------

    expected_yield = Column(Float)

    actual_yield = Column(Float)

    yield_unit = Column(
        Enum(YieldUnit),
    )

    # -------------------------
    # Crop Status
    # -------------------------

    growth_stage = Column(
        Enum(GrowthStage),
    )

    crop_status = Column(
        Enum(CropStatus),
        default=CropStatus.PLANNED,
    )

    irrigation_frequency = Column(
        Enum(IrrigationFrequency),
    )

    # -------------------------
    # Financial
    # -------------------------

    estimated_cost = Column(Float)

    estimated_revenue = Column(Float)

    # -------------------------
    # AI
    # -------------------------

    disease_risk = Column(Float)

    weather_risk = Column(Float)

    ai_recommendation = Column(Text)

    # -------------------------
    # Status
    # -------------------------

    is_active = Column(
        Boolean,
        default=True,
    )

    # -------------------------
    # Audit
    # -------------------------

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
    )

    updated_at = Column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
    )

    # -------------------------
    # Relationships
    # -------------------------

    farm = relationship(
        "Farm",
        back_populates="crops",
    )