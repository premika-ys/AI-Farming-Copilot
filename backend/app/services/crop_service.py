from sqlalchemy.orm import Session

from app.repositories.crop_repository import (
    create_crop,
    delete_crop,
    get_crop_by_id,
    get_crops_by_farm,
    update_crop,
)

from app.schemas.crop import CropCreate, CropUpdate


def create_crop_service(
    db: Session,
    farm_id: int,
    crop: CropCreate,
):
    return create_crop(
        db=db,
        farm_id=farm_id,
        crop=crop,
    )


def get_crops_service(
    db: Session,
    farm_id: int,
):
    return get_crops_by_farm(
        db,
        farm_id,
    )


def get_crop_service(
    db: Session,
    crop_id: int,
):
    crop = get_crop_by_id(
        db,
        crop_id,
    )

    if crop is None:
        raise ValueError("Crop not found.")

    return crop


def update_crop_service(
    db: Session,
    crop_id: int,
    crop_data: CropUpdate,
):
    crop = get_crop_by_id(
        db,
        crop_id,
    )

    if crop is None:
        raise ValueError("Crop not found.")

    return update_crop(
        db,
        crop,
        crop_data,
    )


def delete_crop_service(
    db: Session,
    crop_id: int,
):
    crop = get_crop_by_id(
        db,
        crop_id,
    )

    if crop is None:
        raise ValueError("Crop not found.")

    delete_crop(
        db,
        crop,
    )

    return {
        "message": "Crop deleted successfully."
    }