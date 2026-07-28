from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]

DATASET_PATH = BASE_DIR / "datasets" / "fertilizer_recommendation.csv"

df = pd.read_csv(DATASET_PATH)

print("=" * 60)
print("DATASET SHAPE")
print("=" * 60)
print(df.shape)

print("\n")

print("=" * 60)
print("COLUMN NAMES")
print("=" * 60)
print(df.columns.tolist())

print("\n")

print("=" * 60)
print("DATA TYPES")
print("=" * 60)
print(df.dtypes)

print("\n")

print("=" * 60)
print("MISSING VALUES")
print("=" * 60)
print(df.isnull().sum())

print("\n")

print("=" * 60)
print("DUPLICATES")
print("=" * 60)
print(df.duplicated().sum())

print("\n")

print("=" * 60)
print("TARGET DISTRIBUTION")
print("=" * 60)
print(df["Recommended_Fertilizer"].value_counts())

print("\n")

print("=" * 60)
print("NUMERIC SUMMARY")
print("=" * 60)
print(df.describe())

print("\n")

print("=" * 60)
print("CATEGORICAL SUMMARY")
print("=" * 60)

categorical_columns = df.select_dtypes(include="object").columns

for col in categorical_columns:
    print(f"\n{col}")
    print(df[col].value_counts())