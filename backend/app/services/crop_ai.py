def calculate_crop_score(
    crop,
    soil,
    weather,
):
    score = 0
    reasons = []

    # pH
    if crop.min_ph <= soil.ph <= crop.max_ph:
        score += 25
        reasons.append("Suitable soil pH")

    # Temperature
    if (
        crop.min_temperature
        <= weather["temperature"]
        <= crop.max_temperature
    ):
        score += 25
        reasons.append("Suitable temperature")

    # Nitrogen
    if soil.nitrogen >= crop.nitrogen_required:
        score += 15
        reasons.append("Nitrogen is sufficient")

    # Phosphorus
    if soil.phosphorus >= crop.phosphorus_required:
        score += 15
        reasons.append("Phosphorus is sufficient")

    # Potassium
    if soil.potassium >= crop.potassium_required:
        score += 20
        reasons.append("Potassium is sufficient")

    return score, reasons