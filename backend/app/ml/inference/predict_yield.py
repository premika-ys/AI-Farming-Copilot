import os
import joblib
import pandas as pd

BASE_DIR = os.path.dirname(os.path.dirname(__file__))

MODEL_PATH = os.path.join(
    BASE_DIR,
    "saved_models",
    "yield_model.pkl",
)

# Load model once
model = joblib.load(MODEL_PATH)


def predict_yield(
    crop: str,
    year: int,
    season: str,
    state: str,
    area: float,
    production: float,
    fertilizer: float,
    pesticide: float,
):
    input_df = pd.DataFrame(
        [{
            "crop": crop,
            "year": year,
            "season": season,
            "state": state,
            "area": area,
            "production": production,
            "fertilizer": fertilizer,
            "pesticide": pesticide,
        }]
    )

    prediction = model.predict(input_df)

    return round(float(prediction[0]), 2)