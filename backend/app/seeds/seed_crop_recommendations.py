from app.database.session import SessionLocal
from app.models.crop_recommendation import CropRecommendation

db = SessionLocal()

crops = [
    {
        "crop_name": "Rice",
        "min_ph": 5.5,
        "max_ph": 7.0,
        "min_temperature": 22,
        "max_temperature": 35,
        "min_rainfall": 100,
        "max_rainfall": 300,
        "nitrogen_required": 250,
        "phosphorus_required": 40,
        "potassium_required": 120,
        "growing_days": 120,
        "expected_yield": 5.5,
    },
    {
        "crop_name": "Wheat",
        "min_ph": 6.0,
        "max_ph": 7.5,
        "min_temperature": 15,
        "max_temperature": 25,
        "min_rainfall": 40,
        "max_rainfall": 120,
        "nitrogen_required": 180,
        "phosphorus_required": 60,
        "potassium_required": 80,
        "growing_days": 110,
        "expected_yield": 4.2,
    },
    {
        "crop_name": "Maize",
        "min_ph": 5.8,
        "max_ph": 7.0,
        "min_temperature": 20,
        "max_temperature": 30,
        "min_rainfall": 50,
        "max_rainfall": 150,
        "nitrogen_required": 220,
        "phosphorus_required": 60,
        "potassium_required": 100,
        "growing_days": 95,
        "expected_yield": 6.2,
    },
    {
        "crop_name": "Cotton",
        "min_ph": 5.8,
        "max_ph": 8.0,
        "min_temperature": 21,
        "max_temperature": 32,
        "min_rainfall": 50,
        "max_rainfall": 200,
        "nitrogen_required": 150,
        "phosphorus_required": 50,
        "potassium_required": 100,
        "growing_days": 180,
        "expected_yield": 2.8,
    },
    {
        "crop_name": "Sugarcane",
        "min_ph": 6.0,
        "max_ph": 7.8,
        "min_temperature": 20,
        "max_temperature": 38,
        "min_rainfall": 120,
        "max_rainfall": 300,
        "nitrogen_required": 280,
        "phosphorus_required": 80,
        "potassium_required": 160,
        "growing_days": 365,
        "expected_yield": 80,
    },
]

for crop in crops:
    exists = (
        db.query(CropRecommendation)
        .filter(CropRecommendation.crop_name == crop["crop_name"])
        .first()
    )

    if not exists:
        db.add(CropRecommendation(**crop))
        print(f"Inserted {crop['crop_name']}")
    else:
        print(f"{crop['crop_name']} already exists")

db.commit()
db.close()

print("Crop recommendation data seeded successfully.")