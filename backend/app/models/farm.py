from datetime import datetime

from sqlalchemy import (
    Boolean,
    Column,
    DateTime,
    Enum,
    Float,
    ForeignKey,
    Integer,
    String,
)
from sqlalchemy.orm import relationship

from app.database.database import Base

from app.core.enums import (
    AreaUnit,
    IrrigationType,
    OwnershipType,
    SoilType,
    WaterSource,
)


class Farm(Base):
    __tablename__ = "farms"

    id = Column(Integer, primary_key=True, index=True)

    farmer_id = Column(
        Integer,
        ForeignKey("farmers.id"),
        nullable=False,
    )

    # -------------------------
    # Basic Information
    # -------------------------

    farm_name = Column(String(100), nullable=False)

    farm_code = Column(
        String(50),
        unique=True,
        nullable=False,
    )

    # -------------------------
    # Ownership
    # -------------------------

    ownership_type = Column(
        Enum(OwnershipType),
        nullable=False,
    )

    # -------------------------
    # Land
    # -------------------------

    area = Column(Float, nullable=False)

    area_unit = Column(
        Enum(AreaUnit),
        nullable=False,
    )

    # -------------------------
    # Location
    # -------------------------

    village = Column(String(100), nullable=False)

    taluk = Column(String(100))

    district = Column(String(100), nullable=False)

    state = Column(String(100), nullable=False)

    country = Column(
        String(100),
        default="India",
    )

    postal_code = Column(String(10))

    # -------------------------
    # GPS
    # -------------------------

    latitude = Column(Float)

    longitude = Column(Float)

    elevation = Column(Float)

    # -------------------------
    # Soil
    # -------------------------

    soil_type = Column(
        Enum(SoilType),
    )

    # -------------------------
    # Water
    # -------------------------

    irrigation_type = Column(
        Enum(IrrigationType),
    )

    water_source = Column(
        Enum(WaterSource),
    )

    # -------------------------
    # Status
    # -------------------------

    is_active = Column(
        Boolean,
        default=True,
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
    )

    updated_at = Column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
    )

    # =====================================================
    # Relationships
    # =====================================================

    farmer = relationship(
        "Farmer",
        back_populates="farms",
    )

    crops = relationship(
        "Crop",
        back_populates="farm",
        cascade="all, delete-orphan",
    )

    soil_tests = relationship(
        "Soil",
        back_populates="farm",
        cascade="all, delete-orphan",
    )

    yield_predictions = relationship(
        "YieldPrediction",
        back_populates="farm",
        cascade="all, delete-orphan",
        lazy="selectin",
    )

    fertilizer_recommendations = relationship(
        "FertilizerRecommendation",
        back_populates="farm",
        cascade="all, delete-orphan",
        lazy="selectin",
    )

    disease_predictions = relationship(
        "DiseasePrediction",
        back_populates="farm",
        cascade="all, delete-orphan",
        lazy="selectin",
    )