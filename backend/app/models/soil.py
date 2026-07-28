from datetime import datetime

from sqlalchemy import (
    Column,
    Date,
    DateTime,
    Float,
    ForeignKey,
    Integer,
    Text,
)

from sqlalchemy.orm import relationship

from app.database.database import Base


class Soil(Base):
    __tablename__ = "soil_tests"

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

    test_date = Column(
        Date,
        nullable=False,
    )

    # Soil Properties
    ph = Column(Float, nullable=False)

    nitrogen = Column(Float, nullable=False)

    phosphorus = Column(Float, nullable=False)

    potassium = Column(Float, nullable=False)

    organic_carbon = Column(Float)

    moisture = Column(Float)

    electrical_conductivity = Column(Float)

    notes = Column(Text)

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
    )

    updated_at = Column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
    )

    farm = relationship(
        "Farm",
        back_populates="soil_tests",
    )