from sqlalchemy.orm import Session

from app.models.fertilizer import Fertilizer
from app.schemas.fertilizer import (
    FertilizerCreate,
    FertilizerUpdate,
)


def create_fertilizer(
    db: Session,
    fertilizer: FertilizerCreate,
):
    db_fertilizer = Fertilizer(
        **fertilizer.model_dump()
    )

    db.add(db_fertilizer)
    db.commit()
    db.refresh(db_fertilizer)

    return db_fertilizer


def get_all_fertilizers(
    db: Session,
):
    return (
        db.query(Fertilizer)
        .order_by(Fertilizer.fertilizer_name)
        .all()
    )


def get_fertilizer_by_id(
    db: Session,
    fertilizer_id: int,
):
    return (
        db.query(Fertilizer)
        .filter(Fertilizer.id == fertilizer_id)
        .first()
    )


def get_fertilizer_by_name(
    db: Session,
    fertilizer_name: str,
):
    return (
        db.query(Fertilizer)
        .filter(
            Fertilizer.fertilizer_name == fertilizer_name
        )
        .first()
    )


def update_fertilizer(
    db: Session,
    db_fertilizer: Fertilizer,
    fertilizer: FertilizerUpdate,
):
    update_data = fertilizer.model_dump(
        exclude_unset=True
    )

    for key, value in update_data.items():
        setattr(
            db_fertilizer,
            key,
            value,
        )

    db.commit()
    db.refresh(db_fertilizer)

    return db_fertilizer


def delete_fertilizer(
    db: Session,
    db_fertilizer: Fertilizer,
):
    db.delete(db_fertilizer)
    db.commit()