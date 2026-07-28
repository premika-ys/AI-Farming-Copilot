def generate_weather_advisories(forecast: list):
    advisories = []

    if not forecast:
        return advisories

    today = forecast[0]

    # Heat Alert
    if today["max_temperature"] >= 38:
        advisories.append({
            "type": "Heat Alert",
            "priority": "High",
            "message": "High temperature expected. Increase irrigation and avoid afternoon field work."
        })

    # Rain Alert
    if today["rain"] >= 15:
        advisories.append({
            "type": "Heavy Rain",
            "priority": "High",
            "message": "Heavy rainfall expected. Postpone fertilizer application."
        })

    # Irrigation Recommendation
    if today["rain"] == 0:
        advisories.append({
            "type": "Irrigation",
            "priority": "Medium",
            "message": "No rainfall expected. Irrigation is recommended today."
        })

    # Wind Alert
    if today["wind_speed"] >= 30:
        advisories.append({
            "type": "Wind Alert",
            "priority": "Medium",
            "message": "Strong winds expected. Avoid pesticide spraying."
        })

    # Pleasant Weather
    if (
        22 <= today["max_temperature"] <= 32
        and today["rain"] < 5
    ):
        advisories.append({
            "type": "Good Farming Conditions",
            "priority": "Low",
            "message": "Weather conditions are suitable for most farming activities."
        })

    return advisories