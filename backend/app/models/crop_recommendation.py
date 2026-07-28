from datetime import datetime

from sqlalchemy import (
    Column,
    DateTime,
    Float,
    Integer,
    String,
)

from app.database.database import Base


class CropRecommendation(Base):
    __tablename__ = "crop_recommendations"

    id = Column(
        Integer,
        primary_key=True,
        index=True,
    )

    crop_name = Column(
        String(100),
        unique=True,
        nullable=False,
    )

    # Soil pH
    min_ph = Column(Float, nullable=False)
    max_ph = Column(Float, nullable=False)

    # Temperature (°C)
    min_temperature = Column(Float, nullable=False)
    max_temperature = Column(Float, nullable=False)

    # Rainfall (mm)
    min_rainfall = Column(Float, nullable=False)
    max_rainfall = Column(Float, nullable=False)

    # Nutrient Requirements (kg/ha)
    nitrogen_required = Column(Float, nullable=False)
    phosphorus_required = Column(Float, nullable=False)
    potassium_required = Column(Float, nullable=False)

    # Crop Information
    growing_days = Column(Integer)

    expected_yield = Column(Float)

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
    )

    updated_at = Column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
    )