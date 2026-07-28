# from app.ml.inference.predict_disease import predict_disease


# def detect_disease(image_path: str):
#     """
#     Wrapper for disease prediction.
#     """

#     return predict_disease(image_path)

from app.ml.inference.predict_disease import predict_disease


def detect_disease(image_path: str):
    """
    Wrapper for YOLOv8 disease prediction.

    Parameters
    ----------
    image_path : str
        Path to uploaded leaf image.

    Returns
    -------
    dict
        {
            predicted_disease,
            confidence,
            treatment,
            model_version
        }
    """
    return predict_disease(image_path)