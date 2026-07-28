from ultralytics import YOLO

# Load pretrained YOLOv8 Classification model
model = YOLO("yolov8n-cls.pt")

# Train the model
results = model.train(
    data="app/ml/datasets/plant_disease",
    epochs=5,
    imgsz=224,
    batch=32,
    workers=4,
    device="cpu",      # Change to 0 if you have an NVIDIA GPU
    project="app/ml/runs",
    name="plant_disease_classifier",
    pretrained=True,
)

print("\nTraining Completed Successfully!")

