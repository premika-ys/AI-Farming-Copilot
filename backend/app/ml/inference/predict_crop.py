from pathlib import Path

import joblib
import pandas as pd

# =====================================================
# Paths
# =====================================================

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "saved_models" / "crop_model.pkl"
FEATURE_PATH = BASE_DIR / "saved_models" / "feature_columns.pkl"

# =====================================================
# Load Model Once
# =====================================================

model = joblib.load(MODEL_PATH)
feature_columns = joblib.load(FEATURE_PATH)


# =====================================================
# Prediction Function
# =====================================================

def predict_crop(
    nitrogen: float,
    phosphorus: float,
    potassium: float,
    temperature: float,
    humidity: float,
    ph: float,
    rainfall: float,
):
    """
    Predict the best crop using the trained ML model.
    """

    input_df = pd.DataFrame(
        [[
            nitrogen,
            phosphorus,
            potassium,
            temperature,
            humidity,
            ph,
            rainfall,
        ]],
        columns=feature_columns,
    )

    prediction = model.predict(input_df)[0]

    return {
        "recommended_crop": prediction
    }