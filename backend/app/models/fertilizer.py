from datetime import datetime

from sqlalchemy import Column, DateTime, Float, Integer, String

from app.database.database import Base


class Fertilizer(Base):
    __tablename__ = "fertilizers"

    id = Column(
        Integer,
        primary_key=True,
        index=True,
    )

    fertilizer_name = Column(
        String(100),
        unique=True,
        nullable=False,
    )

    nitrogen = Column(
        Float,
        nullable=False,
        default=0,
    )

    phosphorus = Column(
        Float,
        nullable=False,
        default=0,
    )

    potassium = Column(
        Float,
        nullable=False,
        default=0,
    )

    description = Column(
        String(255),
        nullable=True,
    )

    application_method = Column(
        String(255),
        nullable=True,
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