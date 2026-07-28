import random


TREATMENTS = {
    "Healthy": "No disease detected. Continue regular crop maintenance.",

    "Early Blight": "Apply Mancozeb fungicide every 7-10 days.",

    "Late Blight": "Use Copper Oxychloride or Metalaxyl fungicide.",

    "Leaf Spot": "Remove infected leaves and spray Copper fungicide.",

    "Powdery Mildew": "Apply Sulfur fungicide and improve air circulation.",

    "Black Rot": "Prune infected branches and apply Copper-based fungicide.",
}


def predict_disease(image_path: str):
    """
    Placeholder prediction.
    This will be replaced with YOLOv8 inference.
    """

    diseases = list(TREATMENTS.keys())

    disease = random.choice(diseases)

    confidence = round(random.uniform(0.85, 0.99), 4)

    treatment = TREATMENTS[disease]

    return {
        "predicted_disease": disease,
        "confidence": confidence,
        "treatment": treatment,
        "model_version": "YOLOv8 v1 (Mock)",
    }