from datetime import datetime

from sqlalchemy import (
    Column,
    DateTime,
    Float,
    ForeignKey,
    Integer,
    String,
    Text,
)
from sqlalchemy.orm import relationship

from app.database.database import Base


class DiseasePrediction(Base):
    __tablename__ = "disease_predictions"

    id = Column(Integer, primary_key=True, index=True)

    # -------------------------------------------------
    # Farm Information
    # -------------------------------------------------

    farm_id = Column(
        Integer,
        ForeignKey("farms.id", ondelete="CASCADE"),
        nullable=False,
    )

    crop_name = Column(
        String(100),
        nullable=False,
    )

    # -------------------------------------------------
    # Image
    # -------------------------------------------------

    image_path = Column(
        String(255),
        nullable=False,
    )

    # -------------------------------------------------
    # AI Prediction
    # -------------------------------------------------

    predicted_disease = Column(
        String(150),
        nullable=False,
    )

    confidence = Column(
        Float,
        nullable=False,
    )

    treatment = Column(
        Text,
        nullable=False,
    )

    model_version = Column(
        String(50),
        default="YOLOv8 v1",
    )

    # -------------------------------------------------
    # Timestamp
    # -------------------------------------------------

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
    )

    # -------------------------------------------------
    # Relationships
    # -------------------------------------------------

    farm = relationship(
        "Farm",
        back_populates="disease_predictions",
    )