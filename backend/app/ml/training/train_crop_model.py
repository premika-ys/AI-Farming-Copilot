from pathlib import Path
import joblib
import pandas as pd

from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
)
from sklearn.model_selection import train_test_split

# ====================================================
# Paths
# ====================================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATASET_PATH = BASE_DIR / "datasets" / "Crop_recommendation.csv"
MODEL_DIR = BASE_DIR / "saved_models"

MODEL_DIR.mkdir(exist_ok=True)

# ====================================================
# Load Dataset
# ====================================================

print("=" * 60)
print("Loading Dataset...")
print("=" * 60)

df = pd.read_csv(DATASET_PATH)

# ====================================================
# Features & Target
# ====================================================

X = df.drop("label", axis=1)
y = df["label"]

# ====================================================
# Train Test Split
# ====================================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y,
)

print(f"\nTraining Samples : {len(X_train)}")
print(f"Testing Samples  : {len(X_test)}")

# ====================================================
# Train Model
# ====================================================

print("\nTraining Random Forest Model...\n")

model = RandomForestClassifier(
    n_estimators=200,
    random_state=42,
)

model.fit(X_train, y_train)

# ====================================================
# Prediction
# ====================================================

predictions = model.predict(X_test)

# ====================================================
# Evaluation
# ====================================================

accuracy = accuracy_score(y_test, predictions)

print("=" * 60)
print("MODEL EVALUATION")
print("=" * 60)

print(f"\nAccuracy : {accuracy:.4f}")

print("\nClassification Report\n")
print(classification_report(y_test, predictions))

print("\nConfusion Matrix\n")
print(confusion_matrix(y_test, predictions))

# ====================================================
# Save Model
# ====================================================

joblib.dump(model, MODEL_DIR / "crop_model.pkl")
joblib.dump(list(X.columns), MODEL_DIR / "feature_columns.pkl")

print("\nModel Saved Successfully!")

print("\nSaved Files")

print("crop_model.pkl")
print("feature_columns.pkl")

print("\nTraining Completed Successfully!")