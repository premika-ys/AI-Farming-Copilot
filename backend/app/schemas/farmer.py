from datetime import date, datetime

from pydantic import BaseModel, EmailStr, Field

from app.core.enums import (
    Gender,
    PreferredLanguage,
)


class FarmerCreate(BaseModel):
    # Personal Information
    full_name: str = Field(..., min_length=3, max_length=100)
    phone: str = Field(..., min_length=10, max_length=15)
    email: EmailStr

    age: int = Field(..., ge=18, le=120)
    gender: Gender
    date_of_birth: date | None = None

    # Professional Information
    education: str | None = None
    occupation: str | None = None
    experience_years: int | None = None

    # Financial
    annual_income: float | None = None

    # Preferences
    preferred_language: PreferredLanguage = PreferredLanguage.ENGLISH


class FarmerUpdate(BaseModel):
    full_name: str | None = None
    phone: str | None = None
    email: EmailStr | None = None

    age: int | None = None
    gender: Gender | None = None
    date_of_birth: date | None = None

    education: str | None = None
    occupation: str | None = None
    experience_years: int | None = None

    annual_income: float | None = None

    preferred_language: PreferredLanguage | None = None


class FarmerResponse(BaseModel):
    id: int
    user_id: int

    full_name: str
    phone: str
    email: EmailStr

    age: int
    gender: Gender
    date_of_birth: date | None

    education: str | None
    occupation: str | None
    experience_years: int | None

    annual_income: float | None

    preferred_language: PreferredLanguage

    created_at: datetime
    updated_at: datetime

    model_config = {
        "from_attributes": True
    }