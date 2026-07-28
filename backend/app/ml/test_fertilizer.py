from app.ml.inference.predict_fertilizer import predict_fertilizer

result = predict_fertilizer(
    soil_type="Loamy",
    soil_ph=6.5,
    soil_moisture=40,
    organic_carbon=0.8,
    electrical_conductivity=0.5,
    nitrogen=80,
    phosphorus=40,
    potassium=60,
    temperature=28,
    humidity=70,
    rainfall=1200,
    crop_type="Rice",
    crop_growth_stage="Vegetative",
    season="Kharif",
)

print(result)