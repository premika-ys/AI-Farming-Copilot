from datetime import datetime

from sqlalchemy import (
    Column,
    Date,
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
    Gender,
    PreferredLanguage,
)


class Farmer(Base):
    __tablename__ = "farmers"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False,
        unique=True,
    )

    # Personal Information
    full_name = Column(String(100), nullable=False)

    phone = Column(String(15), nullable=False)

    email = Column(String(100), nullable=False)

    age = Column(Integer, nullable=False)

    gender = Column(
        Enum(Gender),
        nullable=False,
    )

    date_of_birth = Column(Date)

    # Professional Information
    education = Column(String(100))

    occupation = Column(String(100))

    experience_years = Column(Integer)

    # Financial
    annual_income = Column(Float)

    # Preferences
    preferred_language = Column(
        Enum(PreferredLanguage),
        default=PreferredLanguage.ENGLISH,
        nullable=False,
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

    user = relationship(
        "User",
        back_populates="farmer",
    )

    farms = relationship(
        "Farm",
        back_populates="farmer",
        cascade="all, delete-orphan",
    )