import os
import joblib
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

# -----------------------------
# Paths
# -----------------------------

BASE_DIR = os.path.dirname(os.path.dirname(__file__))

DATASET_PATH = os.path.join(
    BASE_DIR,
    "datasets",
    "crop_yield.csv",
)

MODEL_DIR = os.path.join(
    BASE_DIR,
    "saved_models",
)

os.makedirs(MODEL_DIR, exist_ok=True)

MODEL_PATH = os.path.join(
    MODEL_DIR,
    "yield_model.pkl",
)

# -----------------------------
# Load Dataset
# -----------------------------

df = pd.read_csv(DATASET_PATH)

# Remove missing values
df = df.dropna()

# -----------------------------
# Features & Target
# -----------------------------

X = df[
    [
        "crop",
        "year",
        "season",
        "state",
        "area",
        "production",
        "fertilizer",
        "pesticide",
    ]
]

y = df["yield"]

# -----------------------------
# Categorical Columns
# -----------------------------

categorical_columns = [
    "crop",
    "season",
    "state",
]

numeric_columns = [
    "year",
    "area",
    "production",
    "fertilizer",
    "pesticide",
]

# -----------------------------
# Preprocessing
# -----------------------------

preprocessor = ColumnTransformer(
    transformers=[
        (
            "cat",
            OneHotEncoder(handle_unknown="ignore"),
            categorical_columns,
        ),
        (
            "num",
            "passthrough",
            numeric_columns,
        ),
    ]
)

# -----------------------------
# Model
# -----------------------------

model = RandomForestRegressor(
    n_estimators=200,
    random_state=42,
    n_jobs=-1,
)

pipeline = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        ("model", model),
    ]
)

# -----------------------------
# Train/Test Split
# -----------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
)

# -----------------------------
# Train
# -----------------------------

pipeline.fit(
    X_train,
    y_train,
)

# -----------------------------
# Evaluation
# -----------------------------

predictions = pipeline.predict(X_test)

print("=" * 50)
print("Yield Prediction Model")
print("=" * 50)

print(f"R² Score : {r2_score(y_test, predictions):.4f}")
print(f"MAE      : {mean_absolute_error(y_test, predictions):.4f}")

# -----------------------------
# Save Model
# -----------------------------

joblib.dump(
    pipeline,
    MODEL_PATH,
)

print(f"\nModel saved to:\n{MODEL_PATH}")