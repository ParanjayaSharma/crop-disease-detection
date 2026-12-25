from pydantic import BaseModel
from typing import List


class ClassProbability(BaseModel):
    class_name: str
    display_name: str
    confidence: float  # 0-100


class PredictionResponse(BaseModel):
    predicted_class: str
    display_name: str
    crop: str
    is_healthy: bool
    confidence: float  # 0-100
    description: str
    recommendation: str
    top_predictions: List[ClassProbability]
    inference_time_ms: float


class HealthResponse(BaseModel):
    status: str
    model_loaded: bool
    num_classes: int
