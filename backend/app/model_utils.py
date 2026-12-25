"""
Model loading, preprocessing, and inference helpers.
"""

import io
import time
import numpy as np
from PIL import Image

from . import config

_model = None  # lazy-loaded singleton


def _display_name(class_name: str) -> str:
    """'Sugarcane__RedRot' -> 'RedRot', 'Wheat__Black Rust' -> 'Black Rust'."""
    return class_name.split("__", 1)[1] if "__" in class_name else class_name


def load_model():
    """Load the Keras model once and cache it. Raises a clear error if missing."""
    global _model
    if _model is not None:
        return _model

    import tensorflow as tf  # imported here so the API can still start without TF for quick smoke tests

    import os
    if not os.path.exists(config.MODEL_PATH):
        raise FileNotFoundError(
            f"Model file not found at '{config.MODEL_PATH}'. "
            f"Copy your trained 'best_model_finetuned.keras' into backend/app/model/, "
            f"or set the MODEL_PATH environment variable."
        )

    _model = tf.keras.models.load_model(config.MODEL_PATH)
    return _model


def _apply_preprocessing(arr: np.ndarray) -> np.ndarray:
    """Apply the preprocessing scheme configured in config.PREPROCESSING."""
    mode = config.PREPROCESSING.lower()

    if mode == "none":
        return arr  # model has its own Rescaling/preprocessing layer built in

    if mode == "rescale":
        return arr / 255.0

    # Common tf.keras.applications preprocess_input variants.
    import tensorflow as tf
    if mode == "efficientnet":
        return tf.keras.applications.efficientnet.preprocess_input(arr)
    if mode == "resnet50":
        return tf.keras.applications.resnet50.preprocess_input(arr)
    if mode == "mobilenet_v2":
        return tf.keras.applications.mobilenet_v2.preprocess_input(arr)
    if mode == "vgg16":
        return tf.keras.applications.vgg16.preprocess_input(arr)

    raise ValueError(f"Unknown PREPROCESSING mode in config.py: '{config.PREPROCESSING}'")


def preprocess_image(file_bytes: bytes) -> np.ndarray:
    """Bytes -> model-ready batch of shape (1, H, W, 3)."""
    image = Image.open(io.BytesIO(file_bytes)).convert("RGB")
    image = image.resize((config.IMAGE_SIZE[1], config.IMAGE_SIZE[0]))  # PIL wants (W, H)
    arr = np.array(image, dtype=np.float32)
    arr = _apply_preprocessing(arr)
    return np.expand_dims(arr, axis=0)


def _softmax_if_needed(vec: np.ndarray) -> np.ndarray:
    """If the model's last layer has no activation, outputs won't sum to ~1 — fix that here."""
    total = float(np.sum(vec))
    if 0.98 <= total <= 1.02 and np.all(vec >= -1e-6):
        return vec
    exp = np.exp(vec - np.max(vec))
    return exp / np.sum(exp)


def predict(file_bytes: bytes):
    """Run inference and return (sorted_indices, probabilities, inference_time_ms)."""
    model = load_model()
    batch = preprocess_image(file_bytes)

    start = time.perf_counter()
    raw = model.predict(batch, verbose=0)[0]
    elapsed_ms = (time.perf_counter() - start) * 1000

    probs = _softmax_if_needed(np.asarray(raw, dtype=np.float64))
    order = np.argsort(probs)[::-1]
    return order, probs, elapsed_ms


def class_display_name(class_name: str) -> str:
    return _display_name(class_name)
