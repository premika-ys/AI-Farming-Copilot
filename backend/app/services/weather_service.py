from sqlalchemy.orm import Session

from app.integrations.weather.client import (
    get_current_weather,
    get_weather_forecast,
)
from app.repositories.farm_repository import get_farm_coordinates
from app.services.weather_intelligence import generate_weather_advisories


# -------------------------------------------------
# Existing Weather Service (Manual Latitude/Longitude)
# -------------------------------------------------

async def get_weather_service(
    latitude: float,
    longitude: float,
):
    data = await get_current_weather(
        latitude,
        longitude,
    )

    current = data["current"]

    return {
        "temperature": current["temperature_2m"],
        "humidity": current["relative_humidity_2m"],
        "apparent_temperature": current["apparent_temperature"],
        "precipitation": current["precipitation"],
        "rain": current["rain"],
        "weather_code": current["weather_code"],
        "cloud_cover": current["cloud_cover"],
        "pressure": current["pressure_msl"],
        "surface_pressure": current["surface_pressure"],
        "wind_speed": current["wind_speed_10m"],
        "wind_direction": current["wind_direction_10m"],
    }


# -------------------------------------------------
# Production Weather Service (Farm ID)
# -------------------------------------------------

async def get_weather_by_farm(
    db: Session,
    farm_id: int,
):
    farm = get_farm_coordinates(
        db,
        farm_id,
    )

    if farm is None:
        raise ValueError("Farm not found.")

    if farm["latitude"] is None or farm["longitude"] is None:
        raise ValueError(
            "Farm does not have GPS coordinates."
        )

    data = await get_current_weather(
        farm["latitude"],
        farm["longitude"],
    )

    current = data["current"]

    return {
        "farm_id": farm["id"],
        "farm_name": farm["farm_name"],
        "latitude": farm["latitude"],
        "longitude": farm["longitude"],
        "temperature": current["temperature_2m"],
        "humidity": current["relative_humidity_2m"],
        "apparent_temperature": current["apparent_temperature"],
        "precipitation": current["precipitation"],
        "rain": current["rain"],
        "weather_code": current["weather_code"],
        "cloud_cover": current["cloud_cover"],
        "pressure": current["pressure_msl"],
        "surface_pressure": current["surface_pressure"],
        "wind_speed": current["wind_speed_10m"],
        "wind_direction": current["wind_direction_10m"],
    }


# -------------------------------------------------
# 7-Day Weather Forecast (Farm ID)
# -------------------------------------------------

async def get_forecast_by_farm(
    db: Session,
    farm_id: int,
):
    farm = get_farm_coordinates(
        db,
        farm_id,
    )

    if farm is None:
        raise ValueError("Farm not found.")

    if farm["latitude"] is None or farm["longitude"] is None:
        raise ValueError(
            "Farm does not have GPS coordinates."
        )

    data = await get_weather_forecast(
        farm["latitude"],
        farm["longitude"],
    )

    daily = data["daily"]

    forecast = []

    for i in range(len(daily["time"])):
        forecast.append(
            {
                "date": daily["time"][i],
                "weather_code": daily["weather_code"][i],
                "max_temperature": daily["temperature_2m_max"][i],
                "min_temperature": daily["temperature_2m_min"][i],
                "rain": daily["precipitation_sum"][i],
                "precipitation_probability": daily["precipitation_probability_max"][i],
                "wind_speed": daily["wind_speed_10m_max"][i],
            }
        )

    advisories = generate_weather_advisories(forecast)

    return {
        "farm_id": farm["id"],
        "farm_name": farm["farm_name"],
        "latitude": farm["latitude"],
        "longitude": farm["longitude"],
        "forecast": forecast,
        "advisories": advisories,
    }