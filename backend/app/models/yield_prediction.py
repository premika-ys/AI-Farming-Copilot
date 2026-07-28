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


class YieldPrediction(Base):
    __tablename__ = "yield_predictions"

    id = Column(
        Integer,
        primary_key=True,
        index=True,
    )

    farm_id = Column(
        Integer,
        ForeignKey("farms.id", ondelete="CASCADE"),
        nullable=False,
    )

    crop_name = Column(
        String(100),
        nullable=False,
    )

    predicted_yield = Column(
        Float,
        nullable=False,
    )

    confidence = Column(
        Float,
        nullable=False,
    )

    model_version = Column(
        String(50),
        default="v1.0",
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
    )

    farm = relationship(
        "Farm",
        back_populates="yield_predictions",
        lazy="selectin",
    )