from pydantic import BaseModel


class CurrentWeather(BaseModel):
    temperature: float
    humidity: float
    apparent_temperature: float
    precipitation: float
    rain: float
    weather_code: int
    cloud_cover: int
    pressure: float
    surface_pressure: float
    wind_speed: float
    wind_direction: float