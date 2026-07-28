from datetime import datetime

from sqlalchemy import (
    Column,
    DateTime,
    Float,
    ForeignKey,
    Integer,
    String,
)
from sqlalchemy.orm import relationship

from app.database.database import Base


class FertilizerRecommendation(Base):
    __tablename__ = "fertilizer_recommendations"

    id = Column(Integer, primary_key=True, index=True)

    farm_id = Column(
        Integer,
        ForeignKey("farms.id", ondelete="CASCADE"),
        nullable=False,
    )

    crop_name = Column(
        String(100),
        nullable=False,
    )

    nitrogen = Column(Float, nullable=False)

    phosphorus = Column(Float, nullable=False)

    potassium = Column(Float, nullable=False)

    temperature = Column(Float, nullable=False)

    humidity = Column(Float, nullable=False)

    rainfall = Column(Float, nullable=False)

    recommended_fertilizer = Column(
        String(100),
        nullable=False,
    )

    confidence = Column(
        Float,
        nullable=False,
    )

    model_version = Column(
        String(50),
        nullable=False,
        default="Random Forest v1",
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
    )

    farm = relationship(
        "Farm",
        back_populates="fertilizer_recommendations",
    )