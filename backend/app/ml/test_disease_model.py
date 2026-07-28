from app.ml.inference.predict_disease import predict_disease

result = predict_disease(
    "app/ml/disease/uploads/533ff9a8-c48d-439d-9a0a-25caeb5457d7.avif"
)

print(result)