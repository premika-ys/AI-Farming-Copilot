from app.ml.inference.predict_crop import predict_crop

result = predict_crop(
    nitrogen=90,
    phosphorus=42,
    potassium=43,
    temperature=21,
    humidity=82,
    ph=6.5,
    rainfall=203,
)

print(result)