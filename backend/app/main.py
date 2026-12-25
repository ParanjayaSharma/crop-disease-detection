"""
FastAPI backend for the Crop Disease Detection project.

Run with:
    uvicorn app.main:app --reload --port 8000

(from inside the backend/ directory)
"""

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from . import config, model_utils
from .disease_info import get_info
from .schemas import PredictionResponse, ClassProbability, HealthResponse

app = FastAPI(
    title="Crop Disease Detection API",
    description="Classifies Paddy, Sugarcane, and Wheat leaf images into 17 health/disease classes.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=config.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

ALLOWED_CONTENT_TYPES = {"image/jpeg", "image/jpg", "image/png", "image/webp"}


@app.on_event("startup")
def _warm_up_model():
    """Load the model at startup so the first real request isn't slow."""
    try:
        model_utils.load_model()
        print(f"[startup] Model loaded successfully from {config.MODEL_PATH}")
    except Exception as exc:  # noqa: BLE001 - we want the server to still start
        print(f"[startup] WARNING: model failed to load: {exc}")


@app.get("/", tags=["meta"])
def root():
    return {"message": "Crop Disease Detection API is running. See /docs for the interactive API explorer."}


@app.get("/health", response_model=HealthResponse, tags=["meta"])
def health():
    try:
        model_utils.load_model()
        loaded = True
    except Exception:
        loaded = False
    return HealthResponse(status="ok", model_loaded=loaded, num_classes=len(config.CLASS_NAMES))


@app.get("/classes", tags=["meta"])
def list_classes():
    return {
        "classes": config.CLASS_NAMES,
        "count": len(config.CLASS_NAMES),
    }


@app.post("/predict", response_model=PredictionResponse, tags=["inference"])
async def predict(file: UploadFile = File(...)):
    if file.content_type not in ALLOWED_CONTENT_TYPES:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported file type '{file.content_type}'. Upload a JPEG, PNG, or WEBP image.",
        )

    file_bytes = await file.read()
    if not file_bytes:
        raise HTTPException(status_code=400, detail="Uploaded file is empty.")

    try:
        order, probs, elapsed_ms = model_utils.predict(file_bytes)
    except FileNotFoundError as exc:
        raise HTTPException(status_code=500, detail=str(exc))
    except Exception as exc:  # noqa: BLE001
        raise HTTPException(status_code=500, detail=f"Inference failed: {exc}")

    top_idx = int(order[0])
    top_class = config.CLASS_NAMES[top_idx]
    info = get_info(top_class)

    top_predictions = [
        ClassProbability(
            class_name=config.CLASS_NAMES[int(i)],
            display_name=model_utils.class_display_name(config.CLASS_NAMES[int(i)]),
            confidence=round(float(probs[int(i)]) * 100, 2),
        )
        for i in order[: config.TOP_K]
    ]

    return PredictionResponse(
        predicted_class=top_class,
        display_name=model_utils.class_display_name(top_class),
        crop=info["crop"],
        is_healthy=info["is_healthy"],
        confidence=round(float(probs[top_idx]) * 100, 2),
        description=info["description"],
        recommendation=info["recommendation"],
        top_predictions=top_predictions,
        inference_time_ms=round(elapsed_ms, 1),
    )
