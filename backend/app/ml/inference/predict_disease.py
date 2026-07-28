from pathlib import Path

from ultralytics import YOLO

# Load trained model
MODEL_PATH = (
    Path(__file__).resolve().parent.parent
    / "disease"
    / "model"
    / "best.pt"
)

model = YOLO(str(MODEL_PATH))


# Treatment suggestions
TREATMENTS = {
    "Apple___Apple_scab": "Apply Captan or Mancozeb fungicide.",
    "Apple___Black_rot": "Remove infected fruits and spray fungicide.",
    "Apple___Cedar_apple_rust": "Use Myclobutanil fungicide.",
    "Apple___healthy": "Healthy plant. No treatment needed.",

    "Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot":
        "Use Azoxystrobin fungicide.",

    "Corn_(maize)___Common_rust_":
        "Apply Propiconazole fungicide.",

    "Corn_(maize)___Northern_Leaf_Blight":
        "Use Mancozeb fungicide.",

    "Corn_(maize)___healthy":
        "Healthy plant. No treatment needed.",

    "Potato___Early_blight":
        "Spray Chlorothalonil fungicide.",

    "Potato___Late_blight":
        "Apply Metalaxyl fungicide immediately.",

    "Potato___healthy":
        "Healthy plant. No treatment required.",

    "Tomato___Bacterial_spot":
        "Copper bactericide recommended.",

    "Tomato___Early_blight":
        "Apply Mancozeb fungicide.",

    "Tomato___Late_blight":
        "Apply Metalaxyl fungicide.",

    "Tomato___Leaf_Mold":
        "Improve ventilation and spray fungicide.",

    "Tomato___Septoria_leaf_spot":
        "Apply Chlorothalonil fungicide.",

    "Tomato___Spider_mites Two-spotted_spider_mite":
        "Use Miticide spray.",

    "Tomato___Target_Spot":
        "Apply Copper fungicide.",

    "Tomato___Tomato_Yellow_Leaf_Curl_Virus":
        "Control whiteflies and remove infected plants.",

    "Tomato___Tomato_mosaic_virus":
        "Destroy infected plants.",

    "Tomato___healthy":
        "Healthy plant. No treatment needed."
}


def predict_disease(image_path: str):

    result = model.predict(
        source=image_path,
        imgsz=224,
        verbose=False
    )[0]

    probs = result.probs

    class_id = probs.top1

    disease = model.names[class_id]

    confidence = float(probs.top1conf)

    treatment = TREATMENTS.get(
        disease,
        "No treatment information available."
    )

    return {
        "predicted_disease": disease,
        "confidence": confidence,
        "treatment": treatment,
        "model_version": "YOLOv8 Classification v1"
    }