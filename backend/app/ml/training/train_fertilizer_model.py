from pathlib import Path

import joblib
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

BASE_DIR = Path(__file__).resolve().parents[1]

DATASET_PATH = BASE_DIR / "datasets" / "fertilizer_recommendation.csv"
MODEL_PATH = BASE_DIR / "saved_models" / "fertilizer_model.pkl"

print("=" * 60)
print("Loading dataset...")
print("=" * 60)

df = pd.read_csv(DATASET_PATH)

# -------------------------
# Features used by backend
# -------------------------

FEATURES = [
    "Soil_Type",
    "Soil_pH",
    "Soil_Moisture",
    "Organic_Carbon",
    "Electrical_Conductivity",
    "Nitrogen_Level",
    "Phosphorus_Level",
    "Potassium_Level",
    "Temperature",
    "Humidity",
    "Rainfall",
    "Crop_Type",
    "Crop_Growth_Stage",
    "Season",
]

TARGET = "Recommended_Fertilizer"

X = df[FEATURES]
y = df[TARGET]

categorical_features = [
    "Soil_Type",
    "Crop_Type",
    "Crop_Growth_Stage",
    "Season",
]

numeric_features = [
    "Soil_pH",
    "Soil_Moisture",
    "Organic_Carbon",
    "Electrical_Conductivity",
    "Nitrogen_Level",
    "Phosphorus_Level",
    "Potassium_Level",
    "Temperature",
    "Humidity",
    "Rainfall",
]

preprocessor = ColumnTransformer(
    transformers=[
        (
            "cat",
            OneHotEncoder(handle_unknown="ignore"),
            categorical_features,
        ),
        (
            "num",
            "passthrough",
            numeric_features,
        ),
    ]
)

pipeline = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        (
            "classifier",
            RandomForestClassifier(
                n_estimators=300,
                class_weight="balanced",
                random_state=42,
                n_jobs=-1,
            ),
        ),
    ]
)

print("\nSplitting dataset...")

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y,
)

print("Training Random Forest...")

pipeline.fit(
    X_train,
    y_train,
)

predictions = pipeline.predict(X_test)

accuracy = accuracy_score(
    y_test,
    predictions,
)

print("\n" + "=" * 60)
print("Accuracy")
print("=" * 60)
print(f"{accuracy:.4f}")

print("\n" + "=" * 60)
print("Classification Report")
print("=" * 60)
print(classification_report(y_test, predictions))

joblib.dump(
    pipeline,
    MODEL_PATH,
)

print("\nModel saved successfully.")
print(MODEL_PATH)