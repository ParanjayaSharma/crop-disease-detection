"""
Central configuration for the Crop Disease Detection API.

>>> IMPORTANT — READ BEFORE RUNNING <<<
The values below are sensible defaults for a typical Keras transfer-learning
pipeline trained with `tf.keras.utils.image_dataset_from_directory`. They
must match EXACTLY what you used in your Colab notebook, or predictions will
be wrong even though the server runs fine.

Open your Colab notebook and check:
  1. The image size you passed to `image_dataset_from_directory(..., image_size=?)`
     -> set IMAGE_SIZE below to match.
  2. Whether you rescaled pixels yourself (e.g. a `Rescaling(1./255)` layer,
     or `x/255.0` in a preprocessing step) or used a built-in
     `tf.keras.applications.*.preprocess_input` (EfficientNet/ResNet/MobileNet/etc).
     -> set PREPROCESSING below to match.
  3. The class order. Keras sorts class folders ALPHABETICALLY by default.
     Run this in a notebook cell to get the authoritative order:
         train_ds.class_names
     and paste the exact result into CLASS_NAMES below (order matters!).
"""

import os

# ---------------------------------------------------------------------------
# Model
# ---------------------------------------------------------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.environ.get(
    "MODEL_PATH", os.path.join(BASE_DIR, "model", "best_model_finetuned.keras")
)

# ---------------------------------------------------------------------------
# Preprocessing — verify against your notebook (see docstring above)
# ---------------------------------------------------------------------------
IMAGE_SIZE = (224, 224)  # (height, width) — change if your notebook used a different size

# One of: "rescale" (divide by 255), "none" (model has its own Rescaling/
# preprocessing layer baked in), "efficientnet", "resnet50", "mobilenet_v2", "vgg16"
PREPROCESSING = "resnet50"  # set for your ResNet50 transfer-learning base

# ---------------------------------------------------------------------------
# Classes — MUST match train_ds.class_names from your notebook, in order
# ---------------------------------------------------------------------------
CLASS_NAMES = [
    "Paddy__blast",
    "Paddy__healthy",
    "Paddy__insect",
    "Paddy__stripes",
    "Paddy__tungro",
    "Sugarcane__BacterialBlights",
    "Sugarcane__Healthy",
    "Sugarcane__Mosaic",
    "Sugarcane__RedRot",
    "Sugarcane__Rust",
    "Sugarcane__Yellow",
    "Wheat__Aphid",
    "Wheat__Black Rust",
    "Wheat__Brown Rust",
    "Wheat__Healthy",
    "Wheat__Mite",
    "Wheat__Yellow Rust",
]

# ---------------------------------------------------------------------------
# CORS — Angular dev server origins allowed to call this API
# ---------------------------------------------------------------------------
ALLOWED_ORIGINS = [
    "http://localhost:4200",
    "http://127.0.0.1:4200",
]

TOP_K = 3
