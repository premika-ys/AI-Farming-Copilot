from sqlalchemy.orm import Session

from app.models.farm import Farm
from app.schemas.farm import FarmCreate, FarmUpdate


def create_farm(
    db: Session,
    farmer_id: int,
    farm: FarmCreate,
):
    db_farm = Farm(
        farmer_id=farmer_id,

        # Basic
        farm_name=farm.farm_name,
        farm_code=farm.farm_code,

        # Ownership
        ownership_type=farm.ownership_type,

        # Land
        area=farm.area,
        area_unit=farm.area_unit,

        # Location
        village=farm.village,
        taluk=farm.taluk,
        district=farm.district,
        state=farm.state,
        country=farm.country,
        postal_code=farm.postal_code,

        # GPS
        latitude=farm.latitude,
        longitude=farm.longitude,
        elevation=farm.elevation,

        # Soil
        soil_type=farm.soil_type,

        # Water
        irrigation_type=farm.irrigation_type,
        water_source=farm.water_source,
    )

    db.add(db_farm)
    db.commit()
    db.refresh(db_farm)

    return db_farm


def get_farms_by_farmer(
    db: Session,
    farmer_id: int,
):
    return (
        db.query(Farm)
        .filter(Farm.farmer_id == farmer_id)
        .all()
    )


def get_farm_by_id(
    db: Session,
    farm_id: int,
):
    return (
        db.query(Farm)
        .filter(Farm.id == farm_id)
        .first()
    )


def update_farm(
    db: Session,
    farm: Farm,
    farm_data: FarmUpdate,
):
    update_data = farm_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(farm, key, value)

    db.commit()
    db.refresh(farm)

    return farm


def delete_farm(
    db: Session,
    farm: Farm,
):
    db.delete(farm)
    db.commit()


# ---------------------------------------
# Weather Integration
# ---------------------------------------

def get_farm_coordinates(
    db: Session,
    farm_id: int,
):
    """
    Return farm details required for weather lookup.
    """

    farm = (
        db.query(Farm)
        .filter(Farm.id == farm_id)
        .first()
    )

    if farm is None:
        return None

    return {
        "id": farm.id,
        "farm_name": farm.farm_name,
        "latitude": farm.latitude,
        "longitude": farm.longitude,
    }