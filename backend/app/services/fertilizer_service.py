from sqlalchemy.orm import Session

from app.models.farm import Farm
from app.models.soil import Soil

from app.repositories.crop_recommendation_repository import (
    get_crop_by_name,
)

from app.repositories.fertilizer_repository import (
    get_all_fertilizers,
)

from app.services.crop_recommendation_service import (
    recommend_crop_for_farm,
)

from app.services.fertilizer_ai import (
    recommend_fertilizers,
)


async def get_fertilizer_recommendation(
    db: Session,
    farm_id: int,
):
    # Get Farm
    farm = (
        db.query(Farm)
        .filter(Farm.id == farm_id)
        .first()
    )

    if farm is None:
        raise ValueError("Farm not found.")

    # Latest Soil Test
    soil = (
        db.query(Soil)
        .filter(Soil.farm_id == farm_id)
        .order_by(Soil.test_date.desc())
        .first()
    )

    if soil is None:
        raise ValueError("No soil test found.")

    # Top Crop Recommendation
    crop_results = await recommend_crop_for_farm(
        db,
        farm_id,
    )

    if not crop_results:
        raise ValueError("No crop recommendation available.")

    best_crop_name = crop_results[0]["crop"]

    crop = get_crop_by_name(
        db,
        best_crop_name,
    )

    if crop is None:
        raise ValueError("Crop data not found.")

    fertilizers = get_all_fertilizers(db)

    return recommend_fertilizers(
        soil=soil,
        crop=crop,
        fertilizers=fertilizers,
    )