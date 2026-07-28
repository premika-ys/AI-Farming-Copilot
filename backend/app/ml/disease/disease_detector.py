from app.ml.inference.predict_disease import predict_disease


def detect_disease(image_path: str):
    """
    Wrapper for disease prediction.
    """

    return predict_disease(image_path)