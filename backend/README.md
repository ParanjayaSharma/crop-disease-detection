# Crop Disease Detection — Backend (FastAPI)

Serves your trained Keras model (`best_model_finetuned.keras`) behind a small
REST API for the Angular frontend.

## 1. Put your model in place

Copy your Colab-trained model file to:

```
backend/app/model/best_model_finetuned.keras
```

## 2. Verify the config matches your notebook

Open `app/config.py` and double-check:
- `IMAGE_SIZE` — the size you used in `image_dataset_from_directory(..., image_size=...)`
- `PREPROCESSING` — `"rescale"` (divide by 255) by default. Change this if you used
  `tf.keras.applications.*.preprocess_input` or your model already has its own
  `Rescaling` layer (use `"none"` in that case).
- `CLASS_NAMES` — must match `train_ds.class_names` from your notebook, in the same order.

## 3. Set up the environment

```bash
cd backend
python -m venv .venv

# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
```

> If `tensorflow==2.16.1` doesn't match what you trained with, install the same
> major version you used in Colab instead (e.g. `pip install tensorflow==2.15.0`).

## 4. Run the server

```bash
uvicorn app.main:app --reload --port 8000
```

Then open http://127.0.0.1:8000/docs for the interactive Swagger UI — you can
test `/predict` there directly with a sample image before connecting the frontend.

## API endpoints

| Method | Path        | Description                                   |
|--------|-------------|------------------------------------------------|
| GET    | `/health`   | Server + model load status                     |
| GET    | `/classes`  | List of the 17 class names                      |
| POST   | `/predict`  | Upload an image (`file` field), get a diagnosis |

### Example `/predict` response

```json
{
  "predicted_class": "Wheat__Yellow Rust",
  "display_name": "Yellow Rust",
  "crop": "Wheat",
  "is_healthy": false,
  "confidence": 94.32,
  "description": "...",
  "recommendation": "...",
  "top_predictions": [
    {"class_name": "Wheat__Yellow Rust", "display_name": "Yellow Rust", "confidence": 94.32},
    {"class_name": "Wheat__Brown Rust", "display_name": "Brown Rust", "confidence": 3.1},
    {"class_name": "Wheat__Healthy", "display_name": "Healthy", "confidence": 1.2}
  ],
  "inference_time_ms": 86.4
}
```

## Troubleshooting

**`Inference failed: ... could not be deserialized properly ... Unrecognized keyword arguments passed to Dense: {'quantization_config': None}`**

This means your model was saved with a newer Keras than the one installed
locally — Colab tends to stay on the latest stable release, so it's easy to
end up a version behind. `requirements.txt` is now pinned to the exact
versions confirmed from the training notebook: `tensorflow==2.20.0` and
`keras==3.13.2`. Fix it by reinstalling in your venv:

```bash
pip install --upgrade tensorflow==2.20.0 keras==3.13.2
```

then restart `uvicorn`. If your Colab versions ever change (e.g. you retrain
later), re-check with `import tensorflow as tf, keras; print(tf.__version__, keras.__version__)`
and update both this file and the two lines above to match.
