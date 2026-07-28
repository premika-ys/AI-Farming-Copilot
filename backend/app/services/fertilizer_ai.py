from app.models.crop_recommendation import CropRecommendation
from app.models.fertilizer import Fertilizer
from app.models.soil import Soil


def recommend_fertilizers(
    soil: Soil,
    crop: CropRecommendation,
    fertilizers: list[Fertilizer],
):
    recommendations = []

    deficiencies = []

    # Nitrogen
    if soil.nitrogen < crop.nitrogen_required:
        deficiencies.append("Nitrogen")

    # Phosphorus
    if soil.phosphorus < crop.phosphorus_required:
        deficiencies.append("Phosphorus")

    # Potassium
    if soil.potassium < crop.potassium_required:
        deficiencies.append("Potassium")

    for fertilizer in fertilizers:

        reasons = []

        if (
            "Nitrogen" in deficiencies
            and fertilizer.nitrogen > 0
        ):
            reasons.append("Increase Nitrogen")

        if (
            "Phosphorus" in deficiencies
            and fertilizer.phosphorus > 0
        ):
            reasons.append("Increase Phosphorus")

        if (
            "Potassium" in deficiencies
            and fertilizer.potassium > 0
        ):
            reasons.append("Increase Potassium")

        if reasons:
            recommendations.append(
                {
                    "name": fertilizer.fertilizer_name,
                    "reason": reasons,
                    "description": fertilizer.description,
                    "application_method": fertilizer.application_method,
                }
            )

    return {
        "recommended_crop": crop.crop_name,
        "soil": {
            "nitrogen": soil.nitrogen,
            "phosphorus": soil.phosphorus,
            "potassium": soil.potassium,
        },
        "required": {
            "nitrogen": crop.nitrogen_required,
            "phosphorus": crop.phosphorus_required,
            "potassium": crop.potassium_required,
        },
        "deficiencies": deficiencies,
        "fertilizers": recommendations,
    }