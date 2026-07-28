from pathlib import Path

import joblib
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]

MODEL_PATH = BASE_DIR / "saved_models" / "fertilizer_model.pkl"

model = joblib.load(MODEL_PATH)


def predict_fertilizer(
    soil_type: str,
    soil_ph: float,
    soil_moisture: float,
    organic_carbon: float,
    electrical_conductivity: float,
    nitrogen: int,
    phosphorus: int,
    potassium: int,
    temperature: float,
    humidity: float,
    rainfall: float,
    crop_type: str,
    crop_growth_stage: str,
    season: str,
):
    input_df = pd.DataFrame(
        [
            {
                "Soil_Type": soil_type,
                "Soil_pH": soil_ph,
                "Soil_Moisture": soil_moisture,
                "Organic_Carbon": organic_carbon,
                "Electrical_Conductivity": electrical_conductivity,
                "Nitrogen_Level": nitrogen,
                "Phosphorus_Level": phosphorus,
                "Potassium_Level": potassium,
                "Temperature": temperature,
                "Humidity": humidity,
                "Rainfall": rainfall,
                "Crop_Type": crop_type,
                "Crop_Growth_Stage": crop_growth_stage,
                "Season": season,
            }
        ]
    )

    prediction = model.predict(input_df)

    return prediction[0]